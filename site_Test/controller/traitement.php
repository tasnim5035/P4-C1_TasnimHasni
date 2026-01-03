<?php
include("../config/database.php");

function AddUser($cnx, $data){
    $mdpHash = md5($data['password']);
    $req = "INSERT INTO users(nom,email,password) VALUES ('".$data['user_name']."','".$data['email']."','".$mdpHash."')";
    $res = $cnx->query($req);
}

function getAllUsers($cnx){
    $req = "SELECT * FROM users";
    $res = $cnx->query($req);
    $users_id = $res->fetchAll();
    return $users_id;
}

function LoginUser($cnx, $data){
    $email = $data['email'];
    $password = md5($data['password']);
    $req = "SELECT * FROM users WHERE email='$email' AND password='$password'";
    $res = $cnx->query($req);
    return $res->rowCount() === 1;
}

function DeleteUser($cnx, $userId) {
    $sql = "DELETE FROM users WHERE id = :id";
    $stmt = $cnx->prepare($sql);
    $stmt->bindParam(':id', $userId, PDO::PARAM_INT);
    $stmt->execute();
}

?>