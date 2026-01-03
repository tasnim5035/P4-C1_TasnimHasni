<?php
    $db_server="127.0.0.1";
    $db_username="root";
    $db_pwd="root";
    $db_name="database1";
    $cnx=new PDO("mysql:host=$db_server;dbname=$db_name",$db_username,$db_pwd);
?>
