+# AI Kisan Sathi Sathi

A farm advisory project with crop recommendations, yield and price forecasts, field management, and a separate analytics dashboard.

## Run locally on Windows

1. Install Python 3.11. For the analytics dashboard, also install Node.js and npm.
2. Run `START-APP.cmd` from the repository folder. On the first run it installs dependencies and initializes an empty local database.
3. Open [the main app](http://localhost:8000/app/). Create an account from the login page.
4. To use the separate analytics dashboard, run `START-ANALYTICS.cmd`. The first run installs its dependencies and builds the frontend. Open [analytics](http://localhost:3000/). Its API runs on port 8001.

The May dashboard and profile designs use sample data and are accessible from the 3D homepage. The analytics frontend uses its FastAPI service for predictions.

The main app generates a session signing key at startup. You can set `SECRET_KEY` in `backend_api/.env` to retain sessions across restarts. Keep that value private. For disease model training, see [the dataset instructions](HOW_TO_GET_DATASET.md).
