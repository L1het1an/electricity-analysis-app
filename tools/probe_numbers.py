"""Collect the exact figures the live demonstration will quote."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.data.repository import CSVDataRepository
from src.models import User
from src.services.analytics_service import AnalyticsService

REPO = CSVDataRepository(Path("data/processed"))
SERVICE = AnalyticsService(REPO)


def show(title: str, value) -> None:
    """Print one labelled figure."""
    print(f"{title:<52} {value}")


def main() -> None:
    """Compute every number quoted in the PART 2 script."""
    admin = User(1, "admin", "", "Admin", [])
    multi = User(3, "user_multi", "", "User", [1, 2, 3])

    all_homes = SERVICE.authorize(admin)
    show("admin visible homes", len(all_homes))
    show("user_multi visible homes", len(SERVICE.authorize(multi)))

    appliances = SERVICE.appliance_options()
    names = appliances["appliance_name"].tolist()
    ids = appliances["appliance_id"].tolist()
    show("appliance count", len(names))
    show("appliance names", ", ".join(names))

    fridge_ids = [i for i, n in zip(ids, names) if str(n).strip().lower() == "fridge"]
    ids_no_fridge = [i for i in ids if i not in fridge_ids]
    show("fridge appliance_id", fridge_ids)

    homes_multi = SERVICE.authorize(multi)
    kpi3 = SERVICE.kpi_table(homes_multi, "Day")
    show("user_multi 3 homes, total (Day)", round(kpi3["total_kwh"].sum(), 2))
    for _, row in kpi3.iterrows():
        show(f"  home {int(row['home_id'])}",
             f"{row['total_kwh']:.2f} kWh over {int(row['n_periods'])} days, "
             f"mean {row['mean_per_period_kwh']:.2f}")
    kpi3_no = SERVICE.kpi_table(homes_multi, "Day", appliance_ids=ids_no_fridge)
    show("user_multi 3 homes, no Fridge", round(kpi3_no["total_kwh"].sum(), 2))
    show("user_multi drop (%)",
         round((1 - kpi3_no["total_kwh"].sum() / kpi3["total_kwh"].sum()) * 100, 2))

    five = all_homes[:5]
    kpi5 = SERVICE.kpi_table(five, "Day")
    show("admin 5 homes, total (Day)", round(kpi5["total_kwh"].sum(), 2))
    show("admin 5 homes list", five)
    kpi5_no = SERVICE.kpi_table(five, "Day", appliance_ids=ids_no_fridge)
    show("admin 5 homes, no Fridge", round(kpi5_no["total_kwh"].sum(), 2))
    show("admin 5 homes drop (%)",
         round((1 - kpi5_no["total_kwh"].sum() / kpi5["total_kwh"].sum()) * 100, 2))

    for level in ("Day", "Month", "Year"):
        kpi = SERVICE.kpi_table(homes_multi, level)
        show(f"user_multi 3 homes ({level})",
             f"{kpi['total_kwh'].sum():.2f} kWh over {int(kpi['n_periods'].sum())} periods")

    average = SERVICE.system_average("Day", ids, None, None)
    show("benchmark rows (Day)", len(average))
    show("benchmark homes covered",
         int(average["homes"].max()) if "homes" in average.columns else "n/a")
    show("benchmark mean kWh per home-day", round(average["avg_kwh"].mean(), 3))

    show("colour map", SERVICE.colour_map(five))

    measurements = REPO.load_measurements()
    total_rows = len(measurements)
    fridge_rows = measurements[measurements["appliance_id"].isin(fridge_ids)]
    show("dataset rows", total_rows)
    show("fridge rows", len(fridge_rows))
    show("fridge share (%)", round(100 * len(fridge_rows) / total_rows, 2))
    show("fridge mean kWh per reading",
         round(fridge_rows["energy_consumption"].mean(), 3))
    others = measurements[~measurements["appliance_id"].isin(fridge_ids)]
    show("other appliances mean kWh", round(others["energy_consumption"].mean(), 3))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    main()
