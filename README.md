I will include a video demonstrating this project's functionality on my end in the project files titled "video_example". 

Author: Christopher Becker (cbecker@uoregon.edu) 

Duck ID: 951898825 

Repo: https://github.com/UO-CS322/project-6-rest-chrisbecker95.git 


Description: A simple flask app that uses docker, mongodb, flask, and restfulAPIs. 

Usage: Once docker containers for mongodb and list_api are running with data populated in the database... 

curl http://[host]:[port]/listAll shows all data in database 

curl http://[host]:[port]/listOpenOnly shows all open times in database 

curl http://[host]:[port]/listCloseOnly shows all close times in database 

json will be used by default but csv can be specified like so... 

curl http://[host]:[port]/listAll/csv 

listOpenOnly and listCloseOnly accept an argument after their specified format to show 
the first "k" entries like so... 

curl http://[host]:[port]/listAll/csv?top=3 

curl http://[host]:[port]/listAll/json?top=3 