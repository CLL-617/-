@echo off
cd /d "%~dp0traces-backend"
set JAVA_HOME=C:\Program Files\Java\jdk1.8.0_461
"%JAVA_HOME%\bin\java" -jar target\traces-backend-1.0.0.jar
