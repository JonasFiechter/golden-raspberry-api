# golden-raspberry-api
API that returns a list of producer with the min and max of intervals respective to their "award".

## How to start
We have two options to run the project, Docker (production-like) and locally using flask command

### Run with Docker (gunicorn)
For that you can type
```bash
docker build -t golden-raspberry-api .
```

And with the image built, you can run it:
```bash
docker run -d -p 8000:8000 --name golden-raspberry-api golden-raspberry-api
```

As the lasst command is detached, you can follow up the logs if you want:
```bash
docker logs -f golden-raspberry-api
```

### Run with Flask (Recommended for development)

#### Linux users 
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

#### Windows users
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

And finally start (notice that this runs with the debug flag):
```bat
flask --app main run --debug
```