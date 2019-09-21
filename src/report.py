import stats
from grades import drop_missing_target


def build_report(frame):
    clean = drop_missing_target(frame)
    lines = ["students %d" % len(clean)]
    lines.append("pass rate %.2f" % stats.pass_rate(frame))
    for name, count in stats.band_counts(frame).items():
        lines.append("band %s %d" % (name, count))
    return "\n".join(lines)
