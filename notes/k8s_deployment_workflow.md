steps
setup master and worker nodes
setup dns entries on all node
on all nodes
	trun off swap
		slow emergency memory
	install docker
	install https transport
		secure safe download, protect connection between you and server
	add gpg key
		verify install package came from expected publisher 
	intall containered
		along with system and cgroup
		c group look at each specific container, systemd is the middle man, containered passes instruction
	setup kubernete repo in apt config
		apt config is ubuntu/debian/s package manager
	install kubelet, kubectl, kubeadm on all node
		kubelet -> worker/agent on each node
			constant silent background container manager in systemd
		kubeadm -> build/configure cluster setup tool
			cluster is a collection of nodes working together
			boostrap installer of the cluster
		kubectl -> command line remote control for kubernete
			remote control through api service to the pod
on master node
	install calico network -> what is
	install kubernete cluster
on worker node
	join node to cluster
on master node
	lable worker node