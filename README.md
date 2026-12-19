
# UTM Campus Lost & Found Management System

A Python-based Campus Lost & Found Management System
with an Admin Dashboard for UTM Kuala Lumpur.

## 1. Project Setup

Before starting the project, please clone our GitHub
repository and open it in PyCharm.

## 2. Installation

Open the Terminal in PyCharm and install all required
libraries:

```bash
python -m pip install -r requirements.txt
```

### Libraries Used

- **Flet** — Graphical User Interface (GUI)
- **Matplotlib** — Dashboard charts and data visualisation
- **Supabase** — Cloud database and authentication

### Installation Troubleshooting

If you encounter a cryptography installation error,
run the following command:

```bash
python -m pip install --only-binary=cryptography supabase==2.34.3
```

Then run the installation command again.

## 3. Database Setup

Please accept the Supabase invitation.

All group members will use the same Supabase project
and database, which have already been configured
in database.py.

Please follow the existing database structure
when developing your assigned module.

## 4. Project File Structure

| File | Purpose |
|---|---|
| app.py | Admin Login, Sidebar and Navigation |
| dashboard.py | Statistics, Charts and Recent Reports |
| database.py | Supabase Database Connection |
| report.py | Lost & Found Report Submission and Student Validation |
| records.py | Search, Filter, Record Management and Status Update |
| matching.py | Automatic Matching and Confirm / Reject Match |
| models.py | ItemRecord Class |
| test_database.py | Database Connection Testing |
| requirements.txt | Required Python Libraries |
| README.md | Project Documentation and Setup Instructions |

## 5. Run the Application

Run the following command in the PyCharm Terminal:

For live reload during development:

```bash
flet run -d app.py
```

To run the application in a web browser:

```bash
flet run -d --web app.py
```

## 6. Admin Login (Testing)

Admin Email: admin@utmkl.com

The test password will be shared privately.

## 7. Development Guidelines

- Follow our approved project proposal.
- Follow the existing database structure.
- Work on your assigned Python files.
- Use clear and consistent function and variable names.
- Test your module before pushing changes to GitHub.
- Inform the group before modifying shared files
  or database structures.
- Do not upload passwords or secret keys to GitHub.

## 8. Group Responsibilities

| Member | Responsibility | Assigned File |
|---|---|---|
| Jocelyn | Project Leader and Admin Dashboard | app.py, dashboard.py |
| Kaviyarasi | Report Module Development | report.py |
| Huang QiBin | Record Management Development | records.py |
| Yuthikkaa | Matching Module Development | matching.py |

Shared files: database.py and models.py.
