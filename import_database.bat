@echo off
echo Importing database...
mysql -u root < database.sql
echo Done!
pause
