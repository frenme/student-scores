import stats
from grades import baseline_rmse, drop_missing_target, rmse


def build_report(frame):
    clean = drop_missing_target(frame)
    lines = ["students %d" % len(clean)]
    lines.append("pass rate %.2f" % stats.pass_rate(frame))
    for name, count in stats.band_counts(frame).items():
        lines.append("band %s %d" % (name, count))
    lines.extend(school_lines(frame))
    lines.extend(model_lines(frame))
    return "\n".join(lines)


def model_lines(frame):
    return [
        "baseline rmse %.3f" % baseline_rmse(frame, 1),
        "linear rmse %.3f" % rmse(frame, 1, False),
        "linear rmse with grades %.3f" % rmse(frame, 1, True),
    ]


def school_lines(frame):
    means = stats.group_means(frame, "school")
    return ["school %s mean %.2f" % (name, value) for name, value in means.items()]
