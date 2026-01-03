<?php
// logout.php - Secured: Clear session properly, regenerate to prevent fixation.

session_start();
session_regenerate_id(true);
$_SESSION = [];
session_destroy();
header("Location: signup.php");
exit;
?>