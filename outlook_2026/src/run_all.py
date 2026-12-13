"""Run every analysis in order: python -m src.run_all"""
from .analysis import a1_macro, a2_equities, a3_gold, a4_geo, a5_turkey, a6_outlook, a7_extra
from .common import METRICS

if __name__ == "__main__":
    if METRICS.exists():
        METRICS.unlink()
    for mod in (a1_macro, a2_equities, a3_gold, a4_geo, a5_turkey, a6_outlook, a7_extra):
        print(f"running {mod.__name__.split('.')[-1]}")
        mod.run()
    print("done. charts in output/charts, tables in output/tables, numbers in output/metrics.json")
