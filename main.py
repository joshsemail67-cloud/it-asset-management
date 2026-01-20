import sqlite3
import csv
from database import create_table, connect_db

VALID_STATUSES = {"In Use", "Spare", "Repair", "Retired"}

def add_asset():
    asset_id = input("Asset ID (ex: LAP-1001): ").strip()
    device_type = input("Device Type (Laptop/Desktop/Monitor): ").strip()
    assigned_to = input("Assigned To (username or blank): ").strip() or None
    department = input("Department (IT/HR/Finance): ").strip() or None
    status = input("Status (In Use/Spare/Repair/Retired): ").strip()
    purchase_date = input("Purchase Date (YYYY-MM-DD or blank): ").strip() or None

    # Basic validation
    if not asset_id or not device_type:
        print("❌ Asset ID and Device Type are required.")
        return
    if status not in VALID_STATUSES:
        print(f"❌ Invalid status. Choose one of: {', '.join(sorted(VALID_STATUSES))}")
        return

    conn = connect_db()
    cur = conn.cursor()

    try:
        cur.execute(
            """
            INSERT INTO assets (asset_id, device_type, assigned_to, department, status, purchase_date)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (asset_id, device_type, assigned_to, department, status, purchase_date),
        )
        conn.commit()
        print("✅ Asset added.")
    except sqlite3.IntegrityError:
        print("❌ That Asset ID already exists. Try a different one.")
    finally:
        conn.close()

def view_assets():
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("SELECT asset_id, device_type, assigned_to, department, status, purchase_date FROM assets ORDER BY asset_id")
    rows = cur.fetchall()
    conn.close()

    if not rows:
        print("No assets found yet.")
        return

    print("\n--- Assets ---")
    for r in rows:
        print(f"{r[0]} | {r[1]} | assigned_to={r[2]} | dept={r[3]} | status={r[4]} | purchased={r[5]}")

def update_status():
    asset_id = input("Asset ID to update: ").strip()
    new_status = input("New Status (In Use/Spare/Repair/Retired): ").strip()

    if new_status not in VALID_STATUSES:
        print(f"❌ Invalid status. Choose one of: {', '.join(sorted(VALID_STATUSES))}")
        return

    conn = connect_db()
    cur = conn.cursor()
    cur.execute("UPDATE assets SET status = ? WHERE asset_id = ?", (new_status, asset_id))
    conn.commit()

    if cur.rowcount == 0:
        print("❌ Asset not found.")
    else:
        print("✅ Status updated.")
    conn.close()

    
def export_to_csv():
    conn = connect_db()
    cur = conn.cursor()

    cur.execute("""
        SELECT asset_id, device_type, assigned_to, department, status, purchase_date
        FROM assets
        ORDER BY asset_id
    """)
    rows = cur.fetchall()
    conn.close()

    if not rows:
        print("❌ No assets to export.")
        return

    with open("assets_export.csv", mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Asset ID",
            "Device Type",
            "Assigned To",
            "Department",
            "Status",
            "Purchase Date"
        ])
        writer.writerows(rows)

    print("✅ Assets exported to assets_export.csv")


def menu():
    create_table()

    while True:
        print("\nIT Asset Management System")
        print("1) Add Asset")
        print("2) View Assets")
        print("3) Update Asset Status")
        print("4) Export Assets to CSV")
        print("5) Exit")

        choice = input("Select option: ").strip()

        if choice == "1":
            add_asset()
        elif choice == "2":
            view_assets()
        elif choice == "3":
            update_status()
        elif choice == "4":
            export_to_csv()
        elif choice == "5":
            print("Goodbye.")
            break
        else:
            print("❌ Invalid option.")
if __name__ == "__main__":
    menu()