<?php include 'db.php'; $contacts=$conn->query("SELECT * FROM contacts"); ?>
<!DOCTYPE html><html><head><link rel="stylesheet" href="style.css"></head><body>
<h1>Contact Directory</h1>
<a href='add.php'>Add Contact</a>
<table><tr><th>Name</th><th>Phone</th><th>Email</th><th>Group</th><th>Action</th></tr>
<?php while($c=$contacts->fetch_assoc()): ?>
<tr>
<td><?= $c['name'] ?></td>
<td><?= $c['phone'] ?></td>
<td><?= $c['email'] ?></td>
<td><?= $c['group_name'] ?></td>
<td><a href="edit.php?id=<?= $c['id']?>">Edit</a> | 
<a href="delete.php?id=<?= $c['id']?>">Delete</a></td>
</tr>
<?php endwhile; ?></table>
<script src="script.js"></script>
</body></html>