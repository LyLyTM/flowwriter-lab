"""Print the census tables behind the README findings."""
from fractions import Fraction as F

import flowwriter_lab as fw


def pct(x):
    return f"{float(x) * 100:.2f}%"


print("== Evaluation scale ==")
print(f"Chinese: {fw.ZH_LINES} lines / {fw.ZH_WRITERS} writers "
      f"= {fw.lines_per_writer(fw.ZH_LINES, fw.ZH_WRITERS)} lines/writer")
print(f"English: {fw.EN_LINES} lines / {fw.EN_WRITERS} writers "
      f"= {float(fw.lines_per_writer(fw.EN_LINES, fw.EN_WRITERS)):.2f} lines/writer")
print(f"Writer-count ratio {F(fw.ZH_WRITERS, fw.EN_WRITERS)}, "
      f"line-count ratio {float(F(fw.ZH_LINES, fw.EN_LINES)):.2f}x")

print("\n== Chinese rates (abstract) ==")
for name, rate in [("writer ID", fw.ZH_WRITER_ID),
                   ("accurate", fw.ZH_ACCURATE),
                   ("correct", fw.ZH_CORRECT)]:
    print(f"{name}: {pct(rate)}, error {pct(1 - rate)}, "
          f"count if per-line {fw.count_if_line_level(rate, fw.ZH_LINES)}")
print(f"writer ID over 200-way chance: "
      f"{float(fw.id_over_chance(fw.ZH_WRITER_ID, 200)):.1f}x")
lo, hi = fw.frechet_bounds(fw.ZH_ACCURATE, fw.ZH_WRITER_ID)
print(f"both accurate and identified: between {pct(lo)} and {pct(hi)}")
print(f"accurate but writer not identified: at least "
      f"{pct(fw.min_a_without_b(fw.ZH_ACCURATE, fw.ZH_WRITER_ID))}")

print("\n== English rates (separate model, different metrics) ==")
print(f"character accuracy {pct(fw.EN_CHAR_ACC)} (error {pct(1 - fw.EN_CHAR_ACC)}), "
      f"style score {pct(fw.EN_STYLE)}")
print(f"36-way ID chance would be {pct(fw.chance_level(fw.EN_WRITERS))}, "
      f"but style score is not an identification accuracy")

print("\n== Recognition-training data ==")
print(f"generated {fw.GEN_LINES} vs assembled {fw.ASSEMBLED_LINES}: "
      f"ratio {fw.data_ratio()}, saving {pct(fw.data_saving())}")
print(f"relative to the 4,000-line eval: "
      f"{F(fw.GEN_LINES, fw.ZH_LINES)}x vs {F(fw.ASSEMBLED_LINES, fw.ZH_LINES)}x")

print("\n== Toy standard errors for writer ID ==")
print(f"n=4,000 lines: {fw.binomial_se(fw.ZH_WRITER_ID, 4000) * 100:.2f} points")
print(f"n=200 writers (clustered): "
      f"{fw.binomial_se(fw.ZH_WRITER_ID, 200) * 100:.2f} points")
