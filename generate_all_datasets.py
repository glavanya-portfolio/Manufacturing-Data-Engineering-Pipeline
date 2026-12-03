
import pandas as pd
import numpy as np
import random
from pathlib import Path
from datetime import datetime, timedelta

# =====================================================
# 1. PROJECT CONFIGURATION
# =====================================================

random.seed(42)
np.random.seed(42)

BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = BASE_DIR / "data" / "raw"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

START_DATE = datetime(2025, 1, 1)
END_DATE = datetime(2025, 12, 31)

def random_date(start=START_DATE, end=END_DATE):
    days = (end - start).days
    return start + timedelta(days=random.randint(0, days))


# =====================================================
# 2. FACTORIES DATASET
# =====================================================

def generate_factories():

    locations = [
        ("Hyderabad", "Telangana"),
        ("Pune", "Maharashtra"),
        ("Chennai", "Tamil Nadu"),
        ("Bengaluru", "Karnataka"),
        ("Ahmedabad", "Gujarat")
    ]

    records = []

    for i, (city, state) in enumerate(locations, start=1):

        records.append({
            "factory_id": f"F{i:03d}",
            "factory_name": f"{city} Manufacturing Unit",
            "location": city,
            "state": state,
            "established_year": random.randint(2010, 2020),
            "factory_type": random.choice([
                "Automotive",
                "Electronics",
                "Machinery",
                "Industrial Equipment"
            ]),
            "capacity_per_day": random.randint(3000, 7000)
        })

    return pd.DataFrame(records)


# =====================================================
# 3. MACHINES DATASET
# =====================================================

def generate_machines(factories):

    machine_types = [
        "CNC Machine",
        "Hydraulic Press",
        "Assembly Robot",
        "Welding Machine",
        "Injection Molding Machine"
    ]

    records = []

    for i in range(1, 51):

        factory = factories.iloc[(i - 1) // 10]

        records.append({
            "machine_id": f"M{i:04d}",
            "factory_id": factory["factory_id"],
            "machine_name": f"Machine_{i:03d}",
            "machine_type": random.choice(machine_types),
            "installation_date": random_date(
                datetime(2018, 1, 1), datetime(2024, 12, 31)
            ).date(),
            "operational_status": random.choice([
                "Active", "Active", "Active", "Inactive"
            ]),
            "machine_capacity_per_hour": random.randint(50, 200)
        })

    return pd.DataFrame(records)


# =====================================================
# 4. RAW MATERIALS DATASET
# =====================================================

def generate_raw_materials():

    materials = [
        "Steel", "Aluminium", "Copper", "Plastic",
        "Rubber", "Iron", "Glass", "Nickel",
        "Zinc", "Carbon Fiber"
    ]

    records = []

    for i in range(1, 31):

        records.append({
            "material_id": f"RM{i:03d}",
            "material_name": random.choice(materials) + f"_{i}",
            "material_category": random.choice([
                "Metal", "Plastic", "Composite", "Other"
            ]),
            "unit_of_measure": random.choice(["KG", "TON", "LITRE"]),
            "unit_cost": round(random.uniform(20, 1500), 2),
            "supplier_id": f"SUP{random.randint(1, 15):03d}",
            "stock_quantity": random.randint(100, 10000)
        })

    return pd.DataFrame(records)


# =====================================================
# 5. PRODUCTION DATASET
# =====================================================

def generate_production(machines):

    records = []

    for i in range(1, 10001):

        machine = machines.sample(1).iloc[0]

        planned_units = random.randint(100, 500)
        produced_units = random.randint(70, planned_units)
        production_date = random_date()

        records.append({
            "production_id": f"P{i:06d}",
            "batch_id": f"B{i:06d}",
            "factory_id": machine["factory_id"],
            "machine_id": machine["machine_id"],
            "production_date": production_date.date(),
            "shift": random.choice(["Morning", "Evening", "Night"]),
            "product_type": random.choice([
                "Engine Parts", "Electronic Components",
                "Metal Frames", "Plastic Components",
                "Industrial Tools"
            ]),
            "planned_units": planned_units,
            "produced_units": produced_units,
            "production_cost": round(
                produced_units * random.uniform(50, 250), 2
            ),
            "energy_consumption_kwh": round(
                random.uniform(100, 1000), 2
            )
        })

    return pd.DataFrame(records)


# =====================================================
# 6. SENSOR READINGS DATASET
# =====================================================

def generate_sensor_readings(machines):

    records = []

    for i in range(1, 100001):

        machine = machines.sample(1).iloc[0]

        timestamp = random_date() + timedelta(
            hours=random.randint(0, 23),
            minutes=random.randint(0, 59)
        )

        records.append({
            "reading_id": f"SR{i:07d}",
            "machine_id": machine["machine_id"],
            "factory_id": machine["factory_id"],
            "reading_timestamp": timestamp,
            "temperature_c": round(random.uniform(35, 110), 2),
            "vibration_mm_s": round(random.uniform(0.5, 12), 2),
            "pressure_bar": round(random.uniform(2, 15), 2),
            "power_consumption_kw": round(
                random.uniform(5, 80), 2
            )
        })

    return pd.DataFrame(records)


# =====================================================
# 7. MAINTENANCE DATASET
# =====================================================

def generate_maintenance(machines):

    records = []

    for i in range(1, 1001):

        machine = machines.sample(1).iloc[0]

        records.append({
            "maintenance_id": f"MT{i:05d}",
            "machine_id": machine["machine_id"],
            "factory_id": machine["factory_id"],
            "maintenance_date": random_date().date(),
            "maintenance_type": random.choice([
                "Preventive", "Corrective", "Emergency"
            ]),
            "downtime_hours": round(random.uniform(1, 24), 2),
            "maintenance_cost": round(
                random.uniform(1000, 50000), 2
            ),
            "technician_id": f"TECH{random.randint(1, 30):03d}"
        })

    return pd.DataFrame(records)


# =====================================================
# 8. QUALITY INSPECTIONS DATASET
# =====================================================

def generate_quality_inspections(production):

    records = []

    for _, batch in production.iterrows():

        inspected = int(batch["produced_units"])
        defective = random.randint(0, min(30, inspected))

        records.append({
            "inspection_id": f"QI{batch['production_id'][1:]}",
            "batch_id": batch["batch_id"],
            "factory_id": batch["factory_id"],
            "machine_id": batch["machine_id"],
            "inspection_date": batch["production_date"],
            "units_inspected": inspected,
            "defective_units": defective,
            "passed_units": inspected - defective,
            "quality_status": (
                "Pass" if defective <= 5 else "Review"
            ),
            "inspection_type": random.choice([
                "Visual", "Dimensional", "Functional"
            ])
        })

    return pd.DataFrame(records)


# =====================================================
# 9. MATERIAL USAGE DATASET
# =====================================================

def generate_material_usage(production, raw_materials):

    records = []

    for _, batch in production.iterrows():

        material = raw_materials.sample(1).iloc[0]
        quantity = round(random.uniform(5, 100), 2)

        records.append({
            "usage_id": f"MU{batch['production_id'][1:]}",
            "batch_id": batch["batch_id"],
            "factory_id": batch["factory_id"],
            "material_id": material["material_id"],
            "usage_date": batch["production_date"],
            "quantity_used": quantity,
            "unit_cost": material["unit_cost"],
            "total_material_cost": round(
                quantity * material["unit_cost"], 2
            ),
            "wastage_quantity": round(
                quantity * random.uniform(0, 0.08), 2
            )
        })

    return pd.DataFrame(records)


# =====================================================
# 10. INTRODUCE DATA QUALITY ISSUES
# =====================================================

def introduce_data_quality_issues(dataframes):

    # Missing values
    dataframes["production"].loc[10, "produced_units"] = np.nan
    dataframes["machines"].loc[5, "operational_status"] = None
    dataframes["maintenance"].loc[15, "maintenance_cost"] = np.nan

    # Duplicate records
    dataframes["production"] = pd.concat([
        dataframes["production"],
        dataframes["production"].iloc[[10]]
    ], ignore_index=True)

    dataframes["sensor_readings"] = pd.concat([
        dataframes["sensor_readings"],
        dataframes["sensor_readings"].iloc[[20, 30]]
    ], ignore_index=True)

    # Invalid sensor readings
    dataframes["sensor_readings"].loc[
        40, "temperature_c"
    ] = 250

    dataframes["sensor_readings"].loc[
        41, "vibration_mm_s"
    ] = -5

    # Invalid production record
    dataframes["production"].loc[
        25, "produced_units"
    ] = -100

    return dataframes


# =====================================================
# 11. SAVE DATASETS AS CSV
# =====================================================

def save_datasets(dataframes):

    for dataset_name, dataframe in dataframes.items():

        file_path = OUTPUT_DIR / f"{dataset_name}.csv"

        dataframe.to_csv(file_path, index=False)

        print(
            f"Created: {file_path.name} | "
            f"Records: {len(dataframe)}"
        )


# =====================================================
# 12. MAIN EXECUTION
# =====================================================

def main():

    print("\nStarting Manufacturing Dataset Generation...\n")

    factories = generate_factories()
    machines = generate_machines(factories)
    raw_materials = generate_raw_materials()
    production = generate_production(machines)
    sensor_readings = generate_sensor_readings(machines)
    maintenance = generate_maintenance(machines)
    quality_inspections = generate_quality_inspections(production)
    material_usage = generate_material_usage(
        production, raw_materials
    )

    datasets = {
        "factories": factories,
        "machines": machines,
        "production": production,
        "sensor_readings": sensor_readings,
        "maintenance": maintenance,
        "quality_inspections": quality_inspections,
        "raw_materials": raw_materials,
        "material_usage": material_usage
    }

    datasets = introduce_data_quality_issues(datasets)

    save_datasets(datasets)

    print("\nAll datasets generated successfully!")
    print(f"\nOutput folder: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
