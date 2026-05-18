@echo off
REM Helper to run start1.bat from CMD in the project folder E:\java
E:
cd \java
if exist start1.bat (
  echo Running start1.bat in CMD...
  call start1.bat
) else (
  echo start1.bat not found in %cd%
)
pause
