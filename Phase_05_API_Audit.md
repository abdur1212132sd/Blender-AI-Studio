# Phase 5: API Audit

| Method | Path | Function | File |
|---|---|---|---|
| POST | `/login` | login_access_token | `backend\src\api\routes\auth.py` |
| POST | `/register` | register_user | `backend\src\api\routes\auth.py` |
| GET | `/me` | read_users_me | `backend\src\api\routes\auth.py` |
| GET | `/health` | check_health | `backend\src\api\routes\health.py` |
| GET | `/` | list_projects | `backend\src\api\routes\projects.py` |
| POST | `/` | create_project | `backend\src\api\routes\projects.py` |
