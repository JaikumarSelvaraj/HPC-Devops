CDCP 

Role
    ec2-role(ec2_profile_name)
        s3(Get Object & Get Objectversion)
        
        
    codedeployrole
        AWSCodeDeployRole
        
    Piplelinerole
        codepipeline
            Policy 
                S3 - Action
                ARM - S3_bucket
                
                codedeploy - Action
                Resource - * 
            
        
Ec2-web
    ec2_profile_name
        Install codedeploy
    
Create codedeployservice(app)

Create codedeploymentgroup
    add Codedeployservice
    

Codepipleline
    Artifact_store
    
    Source
        S3
            bucket name
            Object keys
    
    Stage
        DeployToEc2
                Codedeployappname
                Deploygroupname
                
Enable Eventbridge

                
    
    
    
    