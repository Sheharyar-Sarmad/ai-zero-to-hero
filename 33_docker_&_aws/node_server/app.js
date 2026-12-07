
const express = require("express");
const { MongoClient } = require("mongodb");
require("dotenv").config();
const morgan = require("morgan");

const app = express();
const PORT = 5050;

// MongoDB configuration
const MONGO_URI = process.env.MONGO_URI;

if (!MONGO_URI) {
    throw new Error("MONGO_URI is missing from env variables!")
}

const DATABASE_NAME = "mongo_with_docker";

const client = new MongoClient(MONGO_URI);

app.use(express.urlencoded({ extended: true }));
app.use(express.json());
app.use(express.static("public"));
app.use(morgan("dev"))

// MongoDB references
let db;
let usersCollection;

// Convert MongoDB documents into frontend-friendly users
function formatUser(user) {
    return {
        id: user._id.toString(),
        name: user.name,
        gmail: user.gmail
    };
}

// Get all users
app.get("/all-users", async (req, res) => {
    try {
        const users = await usersCollection
            .find()
            .toArray();

        res.json(users.map(formatUser));

    } catch (error) {
        console.error("Error fetching users:", error);

        res.status(500).json({
            message: "Failed to fetch users"
        });
    }
});

// Create a new user
app.post("/create-user", async (req, res) => {
    try {
        const { name, gmail } = req.body;

        if (
            typeof name !== "string" ||
            typeof gmail !== "string" ||
            !name.trim() ||
            !gmail.trim()
        ) {
            return res.status(400).json({
                message: "Name and Gmail are required!"
            });
        }

        const new_user = {
            name: name.trim(),
            gmail: gmail.trim()
        };

        // MongoDB automatically generates the _id
        const result = await usersCollection.insertOne(new_user);

        const created_user = {
            ...new_user,
            _id: result.insertedId
        };

        res.status(201).json(formatUser(created_user));

    } catch (error) {
        console.error("Error creating user:", error);

        res.status(500).json({
            message: "Failed to create user"
        });
    }
});

// Connect to MongoDB and start Express
async function startServer() {
    try {
        await client.connect();

        console.log("Connected to MongoDB!");

        db = client.db(DATABASE_NAME);
        usersCollection = db.collection("users");

        // Seed initial users only if the collection is empty
        const userCount = await usersCollection.countDocuments();

        if (userCount === 0) {
            await usersCollection.insertMany([
                {
                    name: "Sheharyar Sarmad",
                    gmail: "sheharyar@gmail.com"
                },
                {
                    name: "Ali Haider",
                    gmail: "alihaider@gmail.com"
                },
                {
                    name: "Bad Boy",
                    gmail: "lockyshit@gmail.com"
                },
                {
                    name: "Fakhar",
                    gmail: "iamfakhar@gmail.com"
                },
                {
                    name: "Rajput Singh",
                    gmail: "rajputeliteclan@gmail.com"
                }
            ]);

            console.log("Initial users inserted!");
        }

        app.listen(PORT, () => {
            console.log(`Server running at http://localhost:${PORT}`);
        });

    } catch (error) {
        console.error("Server startup failed:", error);
        process.exit(1);
    }
}

startServer();
