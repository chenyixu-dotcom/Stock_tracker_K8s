first make sure kubernetes is deployed

write a python application implementing flask
connect to a seperate html file

create Dockerfile and requirment.txt
	Dockerfile -> instruction to create the Docker image for a stable enviroment for the code to run(include stuff like python version, dependency file, what to run)
		example
			FROM python:3.12-slim
			WORKDIR /app
			COPY requirment.txt .
			RUN pip install -r requirment.txt
			COPY . .
			CMD ["python", "stock_tracker.py"]
	requirment.txt -> list of python packages to download
		numpy ....

run docker file to create a docker image in a format docker hub can understand -> 
	username/dockerimage name 
	nameing convention in docker image -> application name: version/tag
	e.g docker build -t chenyixu2008/stock-tracker:v1 .
create deployment config on master
	apply config

for exposing / servicing step
	use expose for quick test application
	manually write service file to have the configuration saved and reusable

Create namespace for the specific project containing:
	argo workflow
	rbac permission file
	deployment file
	service file

link the final result
	http://10.3.13.150:31488/
	