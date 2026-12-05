# golden-raspberry-api
API that returns a list of producer with the min and max of intervals respective to their "award".

> After installing and running, the endpoint will be available in the current pattern http://localhost:8000/producers/awards/intervals

## How to start
We have two options to run the project, Docker (production-like) and locally using flask command

### How to configure and load your `.csv`
The application loads the `.csv` file present in the `dist` folder. Initially it tries loading data with the filename: `movie_list.csv`.

To modify the path, file name or even the `CSV_DELIMETER`:

Create your own `.env` file based on the default `.env.dist` one, where you can find some variables to customize:

```bash
DATA_DIR=dist
DATA_FILENAME=movie_list.csv
CSV_DELIMITER=;
```

## **Run with Docker** (gunicorn)
For that you can type
```bash
docker build -t golden-raspberry-api .
```

And with the image built, you can run it:
```bash
docker run -d -p 8000:8000 --env-file .env --name golden-raspberry-api golden-raspberry-api
```

If you don't want a `.env` file than run:
```bash
docker run -d -p 8000:8000 --name golden-raspberry-api golden-raspberry-api
```

As the lasst command is detached, you can follow up the logs if you want:
```bash
docker logs -f golden-raspberry-api
```

## **Run with Flask** (Recommended for development)

## Linux users 
If you are a Linux user, first install the dependencies.

Ensure install and startup scripts are enabled for execution
```bash
sudo chmod +x install.sh
sudo chmod +x startup.sh
```

Then just run to install
```bash
./install.sh
```

And finally start (notice that this runs with the debug flag):
```bash
./startup.sh
```

## Windows users
For Windows users the setup is almost the same

Start the environment
```bat
python -m venv venv
```

Then run these to activate your environment (CMD)
```bat
venv\Scripts\activate.bat
```

If you use PowerShell activate with this one instead
```ps1
venv\Scripts\Activate.ps1
```

Install the requirements
```bat
pip install -r requirements.txt
```

Read your `.env` variables
```bat
for /f "usebackq tokens=1,* delims==" %A in (".env") do set "%A=%B"
```

And finally start (notice that this runs with the debug flag):
```bat
flask --app main run -p 8000 --debug
```

### Testing
```bash
python -m pytest -v
```