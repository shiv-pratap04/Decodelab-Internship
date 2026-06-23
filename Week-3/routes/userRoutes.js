const express = require('express');
const {
  createUser,
  getUsers,
  getUserById,
  updateUser,
  deleteUser,
  getUserWithTasks,
} = require('../controllers/userController');

const router = express.Router();

router.post('/', createUser);
router.get('/', getUsers);
router.get('/:id', getUserById);
router.get('/:id/tasks', getUserWithTasks);
router.put('/:id', updateUser);
router.delete('/:id', deleteUser);

module.exports = router;
