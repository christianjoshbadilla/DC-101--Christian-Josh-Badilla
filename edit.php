<?php include 'db.php'; $id=$_GET['id'];$c=$conn->query("SELECT * FROM contacts WHERE id=$id")->fetch_assoc(); if($_POST){$stmt=$conn->prepare("UPDATE contacts SET name=?,phone=?,email=?,group_name=? WHERE id=?");$stmt->bind_param("ssssi",$_POST['name'],$_POST['phone'],$_POST['email'],$_POST['group'],$id);$stmt->execute();header("Location:index.php");}?>
<!DOCTYPE html><html><head><link rel='stylesheet' href='style.css'></head><body>
<h2>Edit Contact</h2>
<form method='post'>
<input name='name' value='<?= $c['name']?>'><br>
<input name='phone' value='<?= $c['phone']?>'><br>
<input name='email' value='<?= $c['email']?>'><br>
<input name='group' value='<?= $c['group_name']?>'><br>
<button>Update</button>
</form></body></html>