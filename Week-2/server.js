require("dotenv").config();

const express = require("express");
const cors = require("cors");

const userRoutes = require("./routes/userRoutes");

const app = express();

app.use(cors());
app.use(express.json());

app.use("/api/users", userRoutes);

app.use((req, res) => {
  return res.status(404).json({
    success: false,
    message: "Not Found",
  });
});

app.use((err, req, res, next) => {
  const status = err && Number.isInteger(err.status) ? err.status : 500;

  if (status === 500) {
    return res.status(500).json({
      success: false,
      message: "Internal Server Error",
    });
  }

  return res.status(status).json({
    success: false,
    message: err.message || "Error",
  });
});

process.on("unhandledRejection", (reason) => {
  console.error("Unhandled Rejection:", reason);
});

process.on("uncaughtException", (err) => {
  console.error("Uncaught Exception:", err);
});

const PORT = Number(process.env.PORT) || 5000;

app.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});

