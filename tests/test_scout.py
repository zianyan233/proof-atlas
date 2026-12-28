import unittest
import scout


class Scout(unittest.TestCase):
    def test_reject_url(self):
        with self.assertRaises(ValueError):
            scout.scan('https://example.org','',[],[])

    def test_sections(self):
        body = '<h1>Example</h1>' + ''.join(f'<p id="b{x}">A conjecture</p>' for x in range(19))
        body += '<section id="S10"><h2>Open Questions</h2><p id="q">Does it hold?</p></section>'
        result=scout.scan('2510.09128v2',body,[],[])
        self.assertIn('#S10)',result)
        self.assertIn('#q)',result)
        self.assertNotIn('#b18)',result)

    def test_older_version_and_ticket(self):
        item=dict(id='old',sources=[dict(url='https://arxiv.org/pdf/2510.09128v1.pdf')],scope='')
        ticket=dict(number=5,title='arXiv:2510.09128v3')
        self.assertEqual(scout.overlaps('2510.09128v2',[item],[ticket]),(['old'],['5']))

    def test_ignore_references(self):
        result=scout.scan('2510.09128','<h1>Title</h1><section class="ltx_bibliography"><p>Open problem</p></section>',[],[])
        self.assertIn('No explicit markers',result)

    def test_missing_heading(self):
        with self.assertRaises(ValueError):
            scout.scan('2510.09128','<p>unavailable</p>',[],[])
