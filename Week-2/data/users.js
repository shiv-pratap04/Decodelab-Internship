const users = [
  {
    id: 1,
    name: "John Doe",
    email: "john@example.com",
  },
];

let nextId = 2;

function getAllUsers() {
  return users;
}

function getUserById(id) {
  return users.find((u) => u.id === id) || null;
}

function createUser({ name, email }) {
  const user = { id: nextId++, name, email };
  users.push(user);
  return user;
}

function deleteUserById(id) {
  const idx = users.findIndex((u) => u.id === id);
  if (idx === -1) return false;
  users.splice(idx, 1);
  return true;
}

module.exports = {
  getAllUsers,
  getUserById,
  createUser,
  deleteUserById,
};

