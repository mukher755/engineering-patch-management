
from flask import Flask, render_template, redirect, url_for, request
from db import get_db_connection

app = Flask(__name__)


# Homepage
@app.route("/")
def home():
    return redirect(url_for("deployments"))


# Display all patch deployments
@app.route("/deployments")
def deployments():

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT
            PD.Deployment_ID,
            P.Patch_Name,
            P.Severity,
            S.System_Name,
            ET.Team_Name,
            PD.Deployment_Status,
            PD.Deployment_Date

        FROM PatchDeployments PD

        JOIN Patches P
            ON PD.Patch_ID = P.Patch_ID

        JOIN Systems S
            ON P.System_ID = S.System_ID

        JOIN EngineeringTeams ET
            ON S.Team_ID = ET.Team_ID

        ORDER BY PD.Deployment_ID DESC
    """)

    deployment_records = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "deployments.html",
        deployments=deployment_records
    )


# INSERT (DEMO)
@app.route("/deployments/new", methods=["GET", "POST"])
def add_deployment():

    if request.method == "POST":
        patch_name = request.form["patch_name"]
        system_id = request.form["system_id"]
        severity = request.form["severity"]
        status = request.form["deployment_status"]
        deployment_date = request.form["deployment_date"]

        conn = get_db_connection()
        cursor = conn.cursor()

        try:
            # STAGE 3 DEMO: Begin transaction and set isolation level
            conn.start_transaction(
                isolation_level="REPEATABLE READ"
            )

            # First, add the new patch to the Patches table
            # STAGE 3 DEMO: Parameterized INSERT prevents SQL injection
            cursor.execute("""
                INSERT INTO Patches (System_ID, Patch_Name, Severity)
                VALUES (%s, %s, %s)
            """, (system_id, patch_name, severity))

            # Get the ID of the patch we just created
            new_patch_id = cursor.lastrowid

            # Then, create its deployment record
            cursor.execute("""
                INSERT INTO PatchDeployments
                (Patch_ID, Deployment_Status, Deployment_Date)
                VALUES (%s, %s, %s)
            """, (new_patch_id, status, deployment_date))

            # STAGE 3 DEMO: Commit both INSERT operations together
            conn.commit()

        except Exception:
            # STAGE 3 DEMO: Roll back both operations if an error occurs
            conn.rollback()
            raise

        finally:
            cursor.close()
            conn.close()

        return redirect(url_for("deployments"))

    # Retrieve systems from the database for the dropdown (DEMO)
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT System_ID, System_Name
        FROM Systems
        ORDER BY System_Name
    """)

    systems = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("deployment_form.html", systems=systems)


# UPDATE (DEMO)
@app.route("/deployments/edit/<int:deployment_id>", methods=["GET", "POST"])
def edit_deployment(deployment_id):

    # If the user submits the edited form
    if request.method == "POST":
        patch_name = request.form["patch_name"]
        system_id = request.form["system_id"]
        severity = request.form["severity"]
        status = request.form["deployment_status"]
        deployment_date = request.form["deployment_date"]

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        try:
            # STAGE 3 DEMO: Begin transaction and set isolation level
            conn.start_transaction(
                isolation_level="REPEATABLE READ"
            )

            # Update the patch information
            # STAGE 3 DEMO: Parameterized UPDATE prevents SQL injection
            cursor.execute("""
                UPDATE Patches
                SET Patch_Name = %s,
                    System_ID = %s,
                    Severity = %s
                WHERE Patch_ID = (
                    SELECT Patch_ID
                    FROM PatchDeployments
                    WHERE Deployment_ID = %s
                )
            """, (patch_name, system_id, severity, deployment_id))

            # Update the deployment information
            cursor.execute("""
                UPDATE PatchDeployments
                SET Deployment_Status = %s,
                    Deployment_Date = %s
                WHERE Deployment_ID = %s
            """, (status, deployment_date, deployment_id))

            # STAGE 3 DEMO: Commit both UPDATE operations together
            conn.commit()

        except Exception:
            # STAGE 3 DEMO: Roll back both operations if an error occurs
            conn.rollback()
            raise

        finally:
            cursor.close()
            conn.close()

        return redirect(url_for("deployments"))

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Retrieve the existing deployment information
    # STAGE 3 DEMO: Primary key index supports this lookup
    cursor.execute("""
        SELECT
            PD.Deployment_ID,
            PD.Deployment_Status,
            PD.Deployment_Date,
            P.Patch_Name,
            P.Severity,
            P.Patch_ID,
            S.System_ID
        FROM PatchDeployments PD
        JOIN Patches P ON PD.Patch_ID = P.Patch_ID
        JOIN Systems S ON P.System_ID = S.System_ID
        WHERE PD.Deployment_ID = %s
    """, (deployment_id,))

    deployment = cursor.fetchone()

    # Retrieve systems for the dropdown
    cursor.execute("""
        SELECT System_ID, System_Name
        FROM Systems
        ORDER BY System_Name
    """)

    systems = cursor.fetchall()

    cursor.close()
    conn.close()

    if deployment is None:
        return "Deployment not found", 404

    return render_template(
        "edit_deployment.html",
        deployment=deployment,
        systems=systems
    )


# DELETE (DEMO)
@app.route("/deployments/delete/<int:deployment_id>", methods=["POST"])
def delete_deployment(deployment_id):

    conn = get_db_connection()
    cursor = conn.cursor()

    try:
        # STAGE 3 DEMO: Begin transaction and set isolation level
        conn.start_transaction(
            isolation_level="REPEATABLE READ"
        )

        # STAGE 3 DEMO: Parameterized DELETE prevents SQL injection
        # Primary key index supports this lookup
        cursor.execute("""
            DELETE FROM PatchDeployments
            WHERE Deployment_ID = %s
        """, (deployment_id,))

        conn.commit()

    except Exception:
        # STAGE 3 DEMO: Roll back if an error occurs
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()

    return redirect(url_for("deployments"))


# Reports page
@app.route("/reports")
def reports():

    # Get filters selected by the user (DEMO)
    team_id = request.args.get("team_id", "")
    system_id = request.args.get("system_id", "")
    severity = request.args.get("severity", "")
    status = request.args.get("status", "")
    start_date = request.args.get("start_date", "")
    end_date = request.args.get("end_date", "")

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        # STAGE 3 DEMO: Begin read-only transaction
        # Repeatable Read ensures all SELECT queries use
        # a consistent database snapshot
        conn.start_transaction(
            isolation_level="REPEATABLE READ",
            readonly=True
        )

        # Retrieve dropdown options from MySQL (DEMO)
        cursor.execute("""
            SELECT Team_ID, Team_Name
            FROM EngineeringTeams
            ORDER BY Team_Name
        """)
        teams = cursor.fetchall()

        cursor.execute("""
            SELECT System_ID, System_Name
            FROM Systems
            ORDER BY System_Name
        """)
        systems = cursor.fetchall()

        cursor.execute("""
            SELECT DISTINCT Severity
            FROM Patches
            WHERE Severity IS NOT NULL
            ORDER BY Severity
        """)
        severities = cursor.fetchall()

        cursor.execute("""
            SELECT DISTINCT Deployment_Status
            FROM PatchDeployments
            WHERE Deployment_Status IS NOT NULL
            ORDER BY Deployment_Status
        """)
        statuses = cursor.fetchall()

        # STAGE 3 DEMO: Dynamic parameterized report filters
        # SQL conditions and user-provided values are stored separately
        conditions = []
        values = []

        if team_id:
            conditions.append("ET.Team_ID = %s")
            values.append(team_id)

        if system_id:
            conditions.append("S.System_ID = %s")
            values.append(system_id)

        if severity:
            conditions.append("P.Severity = %s")
            values.append(severity)

        # STAGE 3 DEMO: Supports composite idx_status_date index
        if status:
            conditions.append("PD.Deployment_Status = %s")
            values.append(status)

        # STAGE 3 DEMO: Supports idx_deployment_date index
        # Also supports idx_status_date when status is specified
        if start_date:
            conditions.append("PD.Deployment_Date >= %s")
            values.append(start_date)

        if end_date:
            conditions.append("PD.Deployment_Date <= %s")
            values.append(end_date)

        where_clause = ""
        if conditions:
            where_clause = "WHERE " + " AND ".join(conditions)

        from_clause = """
            FROM PatchDeployments PD
            JOIN Patches P ON PD.Patch_ID = P.Patch_ID
            JOIN Systems S ON P.System_ID = S.System_ID
            JOIN EngineeringTeams ET ON S.Team_ID = ET.Team_ID
        """

        # STAGE 3 DEMO: Retrieve matching deployments
        # Only predefined SQL fragments are inserted into the query
        # User-provided values are passed separately as parameters
        cursor.execute(f"""
            SELECT
                PD.Deployment_ID,
                ET.Team_Name,
                S.System_Name,
                P.Patch_Name,
                P.Severity,
                PD.Deployment_Status,
                PD.Deployment_Date
            {from_clause}
            {where_clause}
            ORDER BY PD.Deployment_Date DESC
        """, values)

        deployment_records = cursor.fetchall()

        # STAGE 3 DEMO: Calculate aggregate report statistics
        # Uses the same filters and transaction snapshot
        # as the deployment records query
        cursor.execute(f"""
            SELECT
                COUNT(*) AS total,
                COALESCE(SUM(CASE WHEN PD.Deployment_Status = 'Successful'
                    THEN 1 ELSE 0 END), 0) AS successful,
                COALESCE(SUM(CASE WHEN PD.Deployment_Status = 'Failed'
                    THEN 1 ELSE 0 END), 0) AS failed,
                COALESCE(SUM(CASE WHEN PD.Deployment_Status = 'Pending'
                    THEN 1 ELSE 0 END), 0) AS pending,
                COALESCE(SUM(CASE WHEN PD.Deployment_Status = 'Deferred'
                    THEN 1 ELSE 0 END), 0) AS deferred
            {from_clause}
            {where_clause}
        """, values)

        statistics = cursor.fetchone()

        if statistics["total"] > 0:
            success_rate = round(
                statistics["successful"] / statistics["total"] * 100, 1
            )
        else:
            success_rate = 0

        # STAGE 3 DEMO: End the read-only transaction
        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()

    # Render the reports page with the retrieved data (DEMO)
    return render_template(
        "reports.html",
        teams=teams,
        systems=systems,
        severities=severities,
        statuses=statuses,
        deployments=deployment_records,
        statistics=statistics,
        success_rate=success_rate,
        selected_team=team_id,
        selected_system=system_id,
        selected_severity=severity,
        selected_status=status,
        start_date=start_date,
        end_date=end_date
    )


if __name__ == "__main__":
    app.run(debug=True)
