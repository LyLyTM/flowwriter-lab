import unittest
from fractions import Fraction as F

import flowwriter_lab as fw


class CensusTest(unittest.TestCase):
    def test_lines_per_writer(self):
        self.assertEqual(fw.lines_per_writer(fw.ZH_LINES, fw.ZH_WRITERS), 20)
        self.assertEqual(fw.lines_per_writer(fw.EN_LINES, fw.EN_WRITERS),
                         F(1087, 36))

    def test_writer_id_over_chance(self):
        self.assertEqual(fw.chance_level(200), F(1, 200))
        self.assertEqual(fw.id_over_chance(fw.ZH_WRITER_ID, 200), F(643, 5))

    def test_counts_if_line_level_are_integers(self):
        self.assertEqual(fw.count_if_line_level(fw.ZH_WRITER_ID, 4000), 2572)
        self.assertEqual(fw.count_if_line_level(fw.ZH_ACCURATE, 4000), 3744)
        self.assertEqual(fw.count_if_line_level(fw.ZH_CORRECT, 4000), 3760)

    def test_correct_minus_accurate(self):
        self.assertEqual(fw.ZH_CORRECT - fw.ZH_ACCURATE, F(1, 250))
        self.assertEqual(
            fw.count_if_line_level(fw.ZH_CORRECT - fw.ZH_ACCURATE, 4000), 16)

    def test_error_rates(self):
        self.assertEqual(1 - fw.ZH_ACCURATE, F(8, 125))
        self.assertEqual(1 - fw.ZH_CORRECT, F(3, 50))
        self.assertEqual(1 - fw.EN_CHAR_ACC, F(59, 1000))

    def test_frechet_joint_readable_and_identified(self):
        lo, hi = fw.frechet_bounds(fw.ZH_ACCURATE, fw.ZH_WRITER_ID)
        self.assertEqual((lo, hi), (F(579, 1000), F(643, 1000)))

    def test_min_readable_but_not_identified(self):
        self.assertEqual(
            fw.min_a_without_b(fw.ZH_ACCURATE, fw.ZH_WRITER_ID), F(293, 1000))

    def test_data_ratio_and_saving(self):
        self.assertEqual(fw.data_ratio(), F(1, 8))
        self.assertEqual(fw.data_saving(), F(7, 8))
        self.assertEqual(F(fw.GEN_LINES, fw.ZH_LINES), 25)
        self.assertEqual(F(fw.ASSEMBLED_LINES, fw.ZH_LINES), 200)

    def test_scale_ratios_between_languages(self):
        self.assertEqual(F(fw.ZH_WRITERS, fw.EN_WRITERS), F(50, 9))
        self.assertEqual(F(fw.ZH_LINES, fw.EN_LINES), F(4000, 1087))

    def test_style_score_is_not_writer_id(self):
        # The 22.1-point gap mixes two different metrics on two models.
        self.assertEqual(fw.ZH_WRITER_ID - fw.EN_STYLE, F(221, 1000))
        self.assertEqual(fw.chance_level(fw.EN_WRITERS), F(1, 36))

    def test_clustered_se_is_much_larger(self):
        se_line = fw.binomial_se(fw.ZH_WRITER_ID, 4000)
        se_writer = fw.binomial_se(fw.ZH_WRITER_ID, 200)
        self.assertAlmostEqual(se_line * 100, 0.76, places=2)
        self.assertAlmostEqual(se_writer * 100, 3.39, places=2)
        self.assertGreater(se_writer, 4 * se_line)


if __name__ == "__main__":
    unittest.main()
