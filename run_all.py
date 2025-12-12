from __future__ import annotations
import os, argparse, subprocess
from .run_batch import run_sweep
from .aggregate import aggregate_results, summarize
from .plots import plot_curves
from .tables import save_summary_table

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="config/base.yaml")
    ap.add_argument("--results", default="results")
    ap.add_argument("--figures", default="report_figures")
    ap.add_argument("--tables", default="report_tables")
    ap.add_argument("--sim_bin", default="src_c/bin/traffic_sim")
    args = ap.parse_args()

    # Build C binary if not exists
    if not os.path.exists(args.sim_bin):
        subprocess.run(["make", "-C", "src_c"], check=True)

    lambdas = [0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35, 0.40]
    controllers = ["fixed", "actuated", "max_pressure"]
    seeds = list(range(10))  # 10 seeds

    run_sweep(args.sim_bin, args.config, args.results, lambdas, controllers, seeds)

    df = aggregate_results(args.results)
    df.to_csv(os.path.join(args.tables, "raw_metrics.csv"), index=False)

    summ = summarize(df)
    save_summary_table(summ, args.tables)
    plot_curves(summ, args.figures)

if __name__ == "__main__":
    main()
