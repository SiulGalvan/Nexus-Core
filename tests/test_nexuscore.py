import hashlib, os, struct, sys, unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from nexuscore import fdt
from nexuscore.engine import Claims, Conflict
from nexuscore import build as B


def tiny_dtb():
    strs = b'compatible\0status\0'
    def prop(n, v):
        return struct.pack('>III', 3, len(v), n) + v + b'\0' * ((-len(v)) % 4)
    st = struct.pack('>I', 1) + b'\0\0\0\0' + prop(0, b'a,b\0') \
        + struct.pack('>I', 1) + b'n\0\0\0' + prop(11, b'okay\0') + struct.pack('>I', 2) \
        + struct.pack('>I', 2) + struct.pack('>I', 9)
    rsv = b'\0' * 16
    o_struct = 40 + len(rsv)
    o_str = o_struct + len(st)
    return struct.pack('>10I', 0xd00dfeed, o_str + len(strs), o_struct, o_str, 40, 17, 16, 0, len(strs), len(st)) + rsv + st + strs


class T(unittest.TestCase):
    def test_fdt_edit_changes_only_target(self):
        d = tiny_dtb()
        o = fdt.set_props(d, {('/n', 'status'): b'disabled\0'})
        c = dict(((p, n), v) for p, n, v in fdt.canon(o))
        self.assertEqual(c[('/n', 'status')], b'disabled\0')
        self.assertEqual(c[('', 'compatible')], b'a,b\0')

    def test_fdt_missing_prop_fails(self):
        with self.assertRaises(ValueError):
            fdt.set_props(tiny_dtb(), {('/x', 'status'): b'x\0'})

    def test_canon_hash_ignores_padding(self):
        d = bytearray(fdt.set_props(tiny_dtb(), {('/n', 'status'): b'disabled\0'}))
        e = bytearray(d)
        i = bytes(d).index(b'disabled\0') + 9
        e[i] = 3                         # byte de relleno
        self.assertNotEqual(bytes(d), bytes(e))
        self.assertEqual(fdt.canon_hash(bytes(d)), fdt.canon_hash(bytes(e)))

    def test_claims(self):
        c = Claims()
        c.add('a', '/x', 'bytes', 0, 10)
        c.add('b', '/x', 'bytes', 10, 20)                 # contiguo: ok
        with self.assertRaises(Conflict):
            c.add('c', '/x', 'bytes', 5, 12)               # solapa
        c.add('a', '/s', 'insert', b'A')
        with self.assertRaises(Conflict):
            c.add('b', '/s', 'insert', b'A')               # misma ancla
        c.add('b', '/s', 'insert', b'B')                   # otra ancla: ok
        c.add('a', '/f', 'file')
        with self.assertRaises(Conflict):
            c.add('b', '/f', 'file')
        with self.assertRaises(Conflict):
            c.add('b', '/f', 'bytes', 0, 1)

    def test_declared_conflict_between_modules(self):
        m1 = (1, 'm1', {'toca': [{'tipo': 'file', 'ruta': '/etc/x'}]}, None)
        m2 = (2, 'm2', {'toca': [{'tipo': 'file', 'ruta': '/etc/x'}]}, None)
        with self.assertRaises(Conflict):
            B.check_declared([m1, m2])

    def test_repo_modules_do_not_clash(self):
        mods = B.load_modules([os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '..', 'renexus', 'modules')]) \
            if os.path.isdir(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '..', 'renexus', 'modules')) else []
        B.check_declared(mods)


class Paquete(unittest.TestCase):
    def test_make_package(self):
        import json, tempfile
        d = tempfile.mkdtemp()
        src = os.path.join(d, 'upd'); os.makedirs(src)
        for f in ('FirmwareUpdater.exe', 'libusb-1.0.dll'):
            open(os.path.join(src, f), 'wb').write(b'x')
        img = os.path.join(src, 'Update.img'); open(img, 'wb').write(b'i')
        cfg = os.path.join(d, 'Config.json'); json.dump({'config': {'a': 1}}, open(cfg, 'w'))
        bg = os.path.join(d, 'f.png'); open(bg, 'wb').write(b'\x89PNG\r\n\x1a\n' + b'0')
        out = os.path.join(d, 'out', 'FirmwareUpdater')
        self.assertEqual(B.make_package(out, img, cfg, bg), [])
        self.assertEqual(sorted(os.listdir(out)), ['Background.png', 'Config.json', 'FirmwareUpdater.exe', 'libusb-1.0.dll'])
        # actualizador suelto (solo Update.img): avisa en vez de fallar
        solo = os.path.join(d, 'solo'); os.makedirs(solo); i2 = os.path.join(solo, 'Update.img'); open(i2, 'wb').write(b'i')
        self.assertEqual(len(B.make_package(os.path.join(d, 'o2'), i2, cfg, bg)), 1)

    def test_make_package_rejects_bad_assets(self):
        import tempfile
        d = tempfile.mkdtemp()
        img = os.path.join(d, 'Update.img'); open(img, 'wb').write(b'i')
        mal = os.path.join(d, 'c.json'); open(mal, 'w').write('{no')
        with self.assertRaises(B.BuildError):
            B.make_package(os.path.join(d, 'o'), img, mal, None)
        sinclave = os.path.join(d, 'd.json'); open(sinclave, 'w').write('{}')
        with self.assertRaises(B.BuildError):
            B.make_package(os.path.join(d, 'o'), img, sinclave, None)
        nopng = os.path.join(d, 'x.png'); open(nopng, 'wb').write(b'GIF89a')
        with self.assertRaises(B.BuildError):
            B.make_package(os.path.join(d, 'o'), img, None, nopng)


if __name__ == '__main__':
    unittest.main()
