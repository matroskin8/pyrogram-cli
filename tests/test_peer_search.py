import ast
import pathlib
import types
import unittest

source = pathlib.Path(__file__).parents[1] / 'tgcli' / 'client.py'
tree = ast.parse(source.read_text())
nodes = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in {'peer_search_text', 'peer_matches'}]
ns = {}
exec(compile(ast.Module(body=nodes, type_ignores=[]), str(source), 'exec'), ns)

class PeerSearchTest(unittest.TestCase):
    def test_name_and_username(self):
        p = types.SimpleNamespace(first_name='Неволин', last_name='Андрей', username='slicktus', title=None)
        for q in ['неволин', 'АНДРЕЙ', 'Неволин Андрей', 'slicktus', '@slicktus']:
            with self.subTest(q=q): self.assertTrue(ns['peer_matches'](p, q))
        self.assertFalse(ns['peer_matches'](p, 'несуществующий'))
    def test_no_username_and_group(self):
        p = types.SimpleNamespace(first_name='Иван', last_name=None, username=None, title=None)
        self.assertTrue(ns['peer_matches'](p, 'иван'))
        group = types.SimpleNamespace(title='Рабочая группа', username='team', first_name=None, last_name=None)
        self.assertTrue(ns['peer_matches'](group, 'группа'))
        self.assertTrue(ns['peer_matches'](group, '@team'))

if __name__ == '__main__': unittest.main()
