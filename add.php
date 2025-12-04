<?php include 'db.php'; if($_POST){$stmt=$conn->prepare("INSERT INTO contacts(name,phone,email,group_name) VALUES(?,?,?,?)");$stmt->bind_param("ssss",$_POST['name'],$_POST['phone'],$_POST['email'],$_POST['group']);$stmt->execute();header("Location:index.php");}?>
<!DOCTYPE html><html><head><link rel='stylesheet' href='style.css'></head><body>
<h2>Add Contact</h2>
<form method='post' onsubmit='return validateForm()'>
<input name='name' placeholder='Name'><br>
<input name='phone' placeholder='Phone'><br>
<input name='email' placeholder='Email'><br>
<input name='group' placeholder='Group'><br>
<button type='submit'>Save</button>
</form>
<script src='script.js'></script></body></html>