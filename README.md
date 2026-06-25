## Project 03 — Python Bootcamp (Tic-Tac-Toe Web App)

### Overview

This project is a web-based implementation of the classic game **Tic-Tac-Toe**, developed in Python using the **Flask** framework.

The goal is to build a layered application with a clean architecture, separating business logic, data access, and web interface. The system also includes an AI opponent based on the **Minimax algorithm**.

### Key Topics

* Web application development with Python
* Flask framework (backend layer)
* REST API design
* Minimax algorithm for game AI
* Layered architecture (MVC-inspired approach)
* Dependency injection principles


### Project Structure

The application is organized into four main layers:

#### Web Layer

Handles HTTP requests and client interaction.

Typical components:

* models (request/response structures)
* modules (web-specific logic)
* routes (Flask endpoints)
* mappers (conversion between web and domain objects)

#### Domain Layer

Contains core business logic of the game.

Includes:

* game models and entities
* service interfaces and implementations
* rules and validation logic

#### Datasource Layer

Responsible for data storage and access.

Includes:

* storage models
* repositories
* mappers between domain and persistence models

#### DI (Dependency Injection) Layer

Defines and wires application dependencies, providing a structured configuration of the system components.

---

### Core Functionality

#### Game Model

The game state is represented using:

* a matrix-based board (integer grid)
* a unique game identifier (UUID)
* current game status

#### Game Service

The central service provides:

* calculation of the next AI move using the **Minimax algorithm**
* validation of game state consistency (ensuring move integrity)
* detection of game completion conditions (win/draw)

Each responsibility is implemented in separate modules for clarity and testability.


### Data Layer

The application uses an in-memory, thread-safe storage mechanism for active games.

Responsibilities include:

* storing active game sessions
* retrieving game state by UUID
* mapping between domain and persistence representations
* ensuring safe concurrent access

A repository abstraction is used to decouple storage logic from business logic.


### Web API

The application exposes a REST endpoint:

**POST** `/game/<uuid>`

#### Behavior:

* accepts the current game state with a user move
* validates the submitted state
* computes the computer’s move
* returns the updated game state

#### Error Handling:

Invalid game states or illegal moves return a structured error response explaining the issue.

#### Multi-game Support:

The system supports multiple concurrent game sessions identified by UUID.


### Architecture and DI

The application uses a simple dependency injection container that defines:

* a singleton in-memory game storage
* repository layer for data access
* service layer for game logic

This ensures loose coupling and easier testing.
