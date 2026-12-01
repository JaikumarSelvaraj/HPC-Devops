					ECS & ECR

ECS -> Elastic container service

Usecase: 5 to 10 container I can go with container.

ECR -> Elastic Container Registry

		EKS -> Elastic Kubernets service
		
		Usecase: Container Orchestration tool

Monolethic Architecture (Tightly Coupled)

	Depended Module

Microservice architecture  (Loosely Coupled)
	
	Independed module
	
	Container comes under MicroService Architecture
	
		Withn 1 server, I am going to create 3 container
		
How will you create container

	Docker file -> Convert -> Image -> Container will run into Server
	
MLops -> ML model -> What is MLops

    AWS Important Topic Load Balancing & AutoScaling

APP Hosting

 Server -> Linux -> appache{httpd} -> /var/www/html/index.html -> 11.150.245.32 -> DNS
 
Load Balancer -> Auto Scaling

Load Blancer - where traffic is less route the traffic towdards that resource.

1)Applicatin LB (ALB) with respect to port redirect sepcific microservice
2)Network LB
3)Classic LB
4)Gateway LB
                        
                        
	we will use it for Microservice (What is Application LB and Network LB) definitely they will ask question
    
Application LB
    Path based routing
    Host based routing
                           
   
What are the main components of ECS?  

Serverless(lambda) 
Fargate(Serverless) Used for ECS

ECS with Ec2
ECS with AWS Fargate(no server maintenance) -> Task -> 


----------------------------------------------------------------------------------------------

ECS
1)First we are going to create cluster (Refer Word Document)

Create Cluster
    Cluster -> cluster name -> Fargate only -> Create

								 					
Create New Task Definiation

	My-New-Task -> Task Roles(Create new role) and attach to it
    
        Role: We need to choose ECS Task not ECS
	
	Docker hub -> httpd:latest (Refer Screenshot)
	
    Create Task Definiation
    
Cluster -> Task(Tab) -> run new task ->  Desire Task(Desired capacity) ->  Security Group allow all TCP -> Create

           service(Tab)-> Same thing we can create through service(Tab) also -> Desired Task(1.2..3..n)

----------------------------------------------------------------------------------------------
	
ECR -> Elastic Container Registry

	Docker Image(Taken from) -> Docker Hub
    
        Without Docker to Use AWS own Image Hub is ECR
	
	First create Ec2
	
			yum install docker
			
			docker info
			docker images
			docker ps
			
            Create dockerfile (with code)
            
			docker built -t hello_world .
		
		
			Repositry -> Image Push
			
			Tag to the image
			push image
