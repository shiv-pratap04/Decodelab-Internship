const {
  getAllUsers,
  getUserById,
  createUser,
  deleteUserById,
} = require("../data/users");

async function getUsers(req, res, next) {
  try {
    return res.status(200).json(getAllUsers());
  } catch (err) {
    return next(err);
  }
}

async function getUser(req, res, next) {
  try {
    const id = Number(req.params.id);
    const user = getUserById(id);

    if (!user) {
      return res.status(404).json({
        success: false,
        message: "User not found",
      });
    }

    return res.status(200).json(user);
  } catch (err) {
    return next(err);
  }
}

async function postUser(req, res, next) {
  try {
    const { name, email } = req.body;
    const user = createUser({ name, email });

    return res.status(201).json({
      success: true,
      message: "User created",
      data: user,
    });
  } catch (err) {
    return next(err);
  }
}

async function deleteUser(req, res, next) {
  try {
    const id = Number(req.params.id);
    deleteUserById(id);
    return res.status(204).send();
  } catch (err) {
    return next(err);
  }
}

module.exports = {
  getUsers,
  getUser,
  postUser,
  deleteUser,
};

