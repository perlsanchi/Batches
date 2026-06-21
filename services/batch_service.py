from config.config_loader import load_config
from database.db import get_connection
from services.csv_service import read_csv
from services.jwt_service import generate_token
from services.email_service import send_email


def run_batch():

    config = load_config()

    df = read_csv(
        config["input"]["csv_path"]
    )

    conn = get_connection()

    cursor = conn.cursor()

    for _, row in df.iterrows():

        cursor.execute(
            """
            INSERT INTO staging_table (
                user_id,
                subject,
                body,
                process_status
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                int(row["user_id"]),
                row["subject"],
                row["body"],
                "I"
            )
        )

    conn.commit()

    cursor.execute("""
        SELECT *
        FROM staging_table
        WHERE process_status = 'I'
    """)

    records = cursor.fetchall()

    token = generate_token("tasha")

    for record in records:

        cursor.execute(
            """
            SELECT customer_name, email
            FROM customer_master
            WHERE user_id = ?
            """,
            (record["user_id"],)
        )

        customer = cursor.fetchone()

        if not customer:
            continue

        cursor.execute(
            """
            UPDATE staging_table
            SET customer_name = ?,
                email = ?,
                process_status = 'P'
            WHERE id = ?
            """,
            (
                customer["customer_name"],
                customer["email"],
                record["id"]
            )
        )

        cursor.execute(
            """
            INSERT INTO nsm_table (
                staging_id,
                email,
                notification_status
            )
            VALUES (?, ?, ?)
            """,
            (
                record["id"],
                customer["email"],
                "N"
            )
        )

    conn.commit()

    cursor.execute("""
        SELECT n.id,
               n.email,
               s.subject,
               s.body
        FROM nsm_table n
        JOIN staging_table s
        ON n.staging_id = s.id
        WHERE n.notification_status = 'N'
    """)

    notifications = cursor.fetchall()

    for notification in notifications:

        success = send_email(
            token,
            notification["email"],
            notification["subject"],
            notification["body"]
        )

        status = "S" if success else "F"

        cursor.execute(
            """
            UPDATE nsm_table
            SET notification_status = ?
            WHERE id = ?
            """,
            (status, notification["id"])
        )

    conn.commit()
    conn.close()

    print("\nBatch completed successfully.")