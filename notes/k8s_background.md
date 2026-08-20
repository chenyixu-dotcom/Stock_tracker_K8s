the problem docker solves
	as a local dev, running with python 3.14, and pushing code up to production server or other enviroment that is outdated will cause the code to crash
	to avoid constant manual tuning on every enviroment,
	we use docker, a containerization platform
		its container is an isolated package that run from host buts is seperated from it
		have a consistent env rather than the host's chaotic env
	docker workflow
		start with docker file that contain instruction/recipe
		run a docker build that read the docker file 
		the build process packaged into  build docker image(pre packed template)
		use docker run
			docker take the image as a fix template
			images stored in registry
			upon the creation of a container, request the image from registry
			container is consistent everywhere
				on dev, test, production...
		you only need to build docker image once
	
kubernetes work with docker
	when you only have one server, docker works fine
	 but when we have multiple server, docker become chaotic and hard to manage
	 kubernetes comes in as an orchistration platform
		 starting containers, stopping them, restarting containers, route traffic, scale container...
	kubernetes management
		pod
			kubernete smalled deployable unit that contain 1 or more container that share netwrok and resources
			manage the pod not the container
		deployment
			kubernete reads config yml file before deployment
			kubernete scheduler decided which node a pod should run on(like controller)
			==desired states== ->
			say we put 200 pods inside desired replics, kubernete saw 198 running, it know the other 2 fail and replace them by it self
		service
			each pod have their own ip
			service track ip
			direct user into stable working pods( do not delete bad pod, only restart)
	kubernete auto scaling
		horizontal scaling(hpa)
			makes more pod
			generally base on cpu usage
		vertical scaling(vpa)
			adjust cpu or memory resources for pods
		cluster scaling
			add more servers

kubernetes architecture
	2 core pieces in a kubernete cluster
		 a set of machines called nodes
			 the worker controled by control plane
			used to run containerized applications
				multiple pod in a node
			container runtime
				run containers on the worker nodes
				pulling container images from registry
				starting and stopping container 
				manage container resources
				can make new containers
			kubelet
				a deamon that run each worker node
				a deamon is a background program that run continuously to manage tasks
				ensure desire state of the pod is maintained
			kube-proxy
				a networking proxy on each node
					a proxy is a intermediary that receive or handle direct network on behalf of another destination
				route trafic onto the correct pod
				ensure traffic is distributed evenly across the pod
		control plane
			responsible for managing the state of the cluster
			 4 parts
				controller manager
					responsible for running controllers that manage the state of the cluster
					consisitently check whether actual cluster matches what we ask for
					take action if don't match
				scheduler
					responsible to schedule pods onto the nodes  
					use information about request and current storage on each node to make decision 
				etcd
					distributed key value store
					used to store information of the clusters
				api server
					primary interface between controller and the nodes
					communicate with service in worker nodes and the other 3 component
					the main gaetweay to cluster state