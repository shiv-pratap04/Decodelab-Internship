const express = require("express");

const {
  getUsers,
  getUser,
  postUser,
  deleteUser,
} = require("../controllers/userController");

const {
  validateUserRules,
  validateUser,
} = require("../middleware/validateUser");

const router = express.Router();

router.get("/", getUsers);
router.get("/:id", getUser);
router.post("/", validateUserRules, validateUser, postUser);
router.delete("/:id", deleteUser);

module.exports = router;

