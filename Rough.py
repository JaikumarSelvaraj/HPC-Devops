			Ec2
Elastic IP
How to Create a Volume
Modify Volume
Snapshot
AMI			
---------------------------------------------------------------------------------------------------------------------
						CDCP

Implementation Practice
1)Lambda
2)CDCP
3)Terraform
---------------------------------------------------------------------------------------------------------------------
AWS Console Password -> $elvaraJ@1

--------------------------------------------------------------------------------------------------------------------
			Hypervisor ( Migration and sanofamily)

Nitro Hypervisor - AWS

Type -1 & Type -2 Hypervisor

Convert image into AMI

aws Trasfer accelration

			SNOW Family

store data on device

1.snowcone 8TB
2.SnowBall 200TB
3.snowmobil Above 200TB

----------------------------------------------------------------------------------------------------------------------------

Important service needs to know during Interview.
Ec2
Role
S3
LB AS
VPC
Load Balancer
Auto Scaling
ECS
ECR
cdcp

----------------------------------------------------------------------------------------------------------------------------
                Migration and SnowFamily


Migration
    On Premises -> On Premises
    One Premises -> Cloud Permises
    Cloud Premises -> Cloud Permises
    Cloud Premises -> On Permises
    
Data Center (6 Layer)
    Server
    Storage
    Network
    Database
    Security
    Application

Migration included
    Server
    Storage
    Database
    Application

Expect
    Network
    Security (This will be take care by Cloud Provider)

Migration Sucessful Strategy
    Rehost(Lift and Shift) 
    Replatform(Lifet, Tinker and shift)
    Repurchase(Drop and Shop)

Huge Data Present is Data

AMI -> Amazon Machine Image

My AMI     
    EC2 take backup using SNAPSHOT/AMI.
    Storage -> Backup -> Data Volume
    AMI -> Full Server Backup

On Permises -> VM -> VMWare -> OVA/OVF

Type 1 -> Native Hypervisor (Bare matel) - Dataceneter -> AWS,AZURE,GCP - Direct VM
Type 2 -> Hosted Hypervisor (Embedded HyperVisor) -> On Hosted OS run VM (pretty slow)


Initailly we should not start big , we should started it from small.

----------------------------------------------------------------------------------------------------------------------------
Create document, what are temptation and what are challanges you were gone through.

God will check whether I am followers of God's word (Jeuss Christ) during tough time to prove on this earth.

Theory Vs Practical
----------------------------------------------------------------------------------------------------------------------------
Convert pain into meaningful. you have to read lot, hear lot.
Then only we will know lot of option,features in the Technology.

Learn Godliness secret in your life now. That is key.
----------------------------------------------------------------------------------------------------------------------------
                                Git Day 1
                                
Cloud Interview question -30%
Devops Interview question - 70%

Git -> Version Control System - Track Code Changes - Rollback - 

                                
                                
                                
                                Git Day 2    
#git branch

Git commit -m "Message" -> For what purpose we commit the git log.

#git log

#git log --oneline

#git(ignore)(From the total no of files if we want to ignore few files) .gitignore

SCM - Source Code Management
git remote -v

Token Generation
Setting -> Developer Setting -> Generate new Token Github GUI)  Why it is needed: to configure github on local env with username and token.

Study Git command - most frequently use

Future Branch -> Not doing commit on master

#git branch
#git branch devuser
#git checkout devuser
#git branch             #git log --oneline
#Edit the file    #git status   #git commit -m "This is my second commit" (commit - Stored on local Repository)     #git log --oneline
#git checkout master        #git log --oneline      #git merge devuser master                              

Not Straightforward
1)Git merge

----------------------------------------------------------------------------------------------------------------------------
                                Git - Day 3

Git - Github -> Distrubted Version Control System(DVCS).

What is feature Branch -> After approval -> merge with Master branch.

    It allows multiple developers to work on the same project, maintain code history, compare changes and collaborate without overwriting each other's work.

git init        -> creates a local repository.    
git rebase
git cherry-pick
git stash
git clone
fork
git reset	Move HEAD or unstage changes
git revert	Create a commit that reverses an earlier commit

Git - Used to track Changes of version control system
Github - Platform to host and collaborate on Git repositories.

Working Directory -> Stagin Area-> Local Repo -> Remote repo

Git branch - Why do we need branches?
- Independent development.
- Avoid modifying production code directly.
- Easy feature development.
- Safe testing before merging.

Git merge - Suppose Developer 1 completes the login feature in the login branch.
Now the team wants to integrate the login feature into the main branch.


git checkout -b <branchname> #switch into new branch and created also 

            ------Git Merge Conflict-----------------

#master branch
#User checkout dev by Senior Developer
    #change file 
#Jn Checkout master - In mean time
    #add commit main branch by "Junior engr"
#Snr Dev commit change 
    #able to commit
    #when merge #will get error conflict
    
Note: Reason Junior Developer Edit on the main branch

#git mergetool (Use this conflict merge)
-------------------------------------------------------------
                    git rebase
                    
From Dev Branch  -> #git rebase master dev  (Copy all the merge from master into dev)         
git cherry-pick ->  which commit need we need to choose from master to dev
git stash  -> Git Stash is a Git command used to temporarily save your unfinished code changes without committing them
git stash pop -> Restore latest stash and remove it from stash list

Difference between git fetch and git pull

Task
Diff Git fetch and git pull ***

    git fetch = Download changes. (Changes not replicate in local server)
    git pull = Download + Integrate changes.
    git pull = git fetch + git merge (by default).
    
how to delete branch and how to retreive branch
git reflog -> Even though your latest commits disappeared from git log .,Accidently reset Git history (git reset --hard HEAD~2) , Git Reflog still shows the previous positions of HEAD. So that we can easily restore it.
git rebase
how to delete commit
Realtime Branching strategy


Git Pormpt - git rebase explain with Example at basic level why we need it, what problem it solves
22 - conflict
Complete Project
----------------------------------------------------------------------------------------------------------------------------
                                Improve Troubleshooting

if you want to familer with Technology Terminology, you have to hear lot of video and read document.
    -> Don't ignore small begining.
    ->  All expert not failed at Big things they fail at small thing
    -> Great things are not done by impulse, but by a series of small things brought together. — Vincent van Gogh
        -> Habits are the compound interest of self-improvement. — James Clear

Systematic approach -> Breaking down ->  Explaining Concept Step by Step ->  

    -> Lot of problem will slove when you do systematic reading.
        -> What is in your mind which is not clearer, we are making clear through proper statement

Out of 10 peopel 9 People they won't do handson, only 1 People do handson.

What are things you are studying Image with your pxeboot
----------------------------------------------------------------------------------------------------------
                            Docker









