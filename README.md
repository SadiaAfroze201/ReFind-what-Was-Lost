<p align="center">
  <img src="assets/ReFind%20Logo.png" width="220" alt="ReFind Logo">
</p>

<h1 align="center">ReFind - What Was Lost</h1>

<p align="center">
  <strong>Lost and Found Management System</strong>
</p>

<p align="center">
  A Python-based application designed to simplify the reporting, searching and recovery of lost belongings.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.15.2-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/GUI-Tkinter-7952B3?style=for-the-badge" alt="Tkinter">
  <img src="https://img.shields.io/badge/Storage-JSON-F59E0B?style=for-the-badge" alt="JSON">
  <img src="https://img.shields.io/badge/Tests-92%20Passed-2EA44F?style=for-the-badge" alt="Tests">
  <img src="https://img.shields.io/badge/Platform-Windows-0078D4?style=for-the-badge" alt="Windows">
</p>

<p align="center">
  <a href="#about-the-project">About</a> •
  <a href="#features">Features</a> •
  <a href="#application-screenshots">Screenshots</a> •
  <a href="#system-design">Architecture</a> •
  <a href="#installation-and-setup">Installation</a> •
  <a href="#testing">Testing</a>
</p>

---

## About the Project
ReFind is a python application which simplifies reporting, finding and retrieving lost property on university campuses, in libraries and similar public spaces.The current system of recovering lost property can be quite problematic, inspiring the creation of ReFind. ReFind provides a local, central location for the general public to register items they have lost and also view items already recorded.

ReFind provides two user interfaces:
- A Command Line Interface (CLI)
- A Graphical User Interface (GUI)

Both interfaces share core application functionality and persistent JSON storage.

This project encompasses use of multiple elements of programming including modularity, use of data structures and search algorithms, input validation, testing and version control.

> Developed as part of the Foundations of Programming and Software Engineering (CSC-44102) module of the MSc Artificial Intelligence and Data Science programme at Keele University.


---


## Project Objectives
- Develop a structured lost and found management system.
- Provide two accessible methods of interacting with the application.
- Implement reusable and maintainable application logic.
- Support efficient item registration, searching and record management.
- Enable contact request creation and management.
- Maintain persistent records between application sessions.
- Evaluate system reliability through automated and manual testing.
- Apply professional software engineering and version control practices.

---

## Features

### Command Line Interface (CLI)

- **Item Registration:** Register lost and found items with automatically generated IDs.
- **Record Viewing:** View all items or browse lost and found records separately.
- **Advanced Search:** Search using individual or combined criteria, including ID, name, category, colour, brand, location and date.
- **Contact Request Management:** Create, view, accept, reject and reply to contact requests.
- **Input Validation:** Reject invalid or incomplete registration details.
- **Persistent Storage:** Save and retrieve records using JSON files.
- **Menu Navigation:** Interact with the application through numbered menus.

### Graphical User Interface (GUI)

- **Dashboard:** Display lost and found item counts and recent records.
- **Sidebar Navigation:** Access the dashboard, lost items, found items and contact request pages.
- **Item Registration:** Register items through a graphical form.
- **Image Selection:** Select and display optional item photographs.
- **Card-Based Layout:** Browse item information through reusable item cards.
- **Multi-Word Search:** Search across multiple item attributes using keywords.
- **Pagination:** Display a maximum of three item cards per page.
- **Contact Request Management:** Create, view, accept, reject and reply to requests through a dedicated interface.
- **Dynamic Refresh:** Update item records, dashboard information and contact requests following relevant operations.
- **User Feedback:** Display confirmation messages, warnings and errors.

### Feature Comparison

| Functionality | CLI | GUI |
|---|:---:|:---:|
| Register lost items | Yes | Yes |
| Register found items | Yes | Yes |
| Automatic ID generation | Yes | Yes |
| View lost and found records | Yes | Yes |
| Attribute-based searching | Yes | Yes |
| Combined search criteria | Yes | Yes |
| Dedicated multi-word search bar | No | Yes |
| Create contact requests | Yes | Yes |
| View contact requests | Yes | Yes |
| Accept or reject requests | Yes | Yes |
| Save request replies | Yes | Yes |
| Input validation | Yes | Yes |
| Persistent JSON storage | Yes | Yes |
| Image selection and display | No | Yes |
| Dashboard overview | No | Yes |
| Card-based item display | No | Yes |
| Pagination | No | Yes |

> Item modification, deletion and item status management are implemented and tested within the core modules but are not currently exposed through the user interfaces.

---

## Application Screenshots

### Dashboard

The dashboard provides an overview of reported lost and found items, together with recently registered records.

<p align="center">
  <img src="docs/screenshot/01_dashboard.png" width="900" alt="ReFind Dashboard">
</p>

### Lost Items Page

Users can browse reported lost belongings through a card-based interface and search using relevant keywords.

<p align="center">
  <img src="docs/screenshot/02_lost_items.png" width="900" alt="Lost Items Page">
</p>

### Found Items Page

The found items page displays belongings reported by users, allowing potential owners to search for their missing possessions.

<p align="center">
  <img src="docs/screenshot/03_found_items.png" width="900" alt="Found Items Page">
</p>

### Multi-Word Search

The GUI supports searching across multiple attributes. For example, searching for `brown wallet` can retrieve records containing both keywords.

<p align="center">
  <img src="docs/screenshot/04_search.png" width="900" alt="Multi-Word Search">
</p>

### Item Registration

Users can register lost or found items by completing the required fields. Brand name and item photo are optional.

<p align="center">
  <img src="docs/screenshot/05_registration.png" width="900" alt="Item Registration">
</p>

### Contact Request Management

The dedicated contact request page allows users to create requests, inspect request details, accept or reject requests and save replies.

<p align="center">
  <img src="docs/screenshot/06_contact_requests.png" width="900" alt="Contact Request Management">
</p>

---

## System Design

### System Architecture

ReFind’s structure is modular in that the user interface is completely separate from both the data layer and core application logic.The structure of ReFind allows the reuse of CLI code within the GUI, preventing redundant code and simplifying future code changes.

<p align="center">
  <img src="docs\screenshot\data_structure.png" width="800" alt="ReFind Data Structure">
</p>

<p align="center">
  <em>Figure 2: System Architecture diagram.</em>
</p>

Both interfaces share functions for item registration, contact requests and storage.


The CLI uses the dedicated item_search.py module, while the GUI implements its own multi-word search and pagination logic.


### Core Application Modules
| Module | Responsibility |
|---|---|
| item_manager.py | Item registration, unique ID generation, validation, record viewing, modification, deletion and status management. |
| item_search.py | Individual and combined search operations. |
| request_manager.py | Contact request creation, ID generation, retrieval, status updates and replies. |
| storage.py | Loading and saving item records and contact requests using JSON files. |


### Data Structures
ReFind utilizes lists and dictionaries as its main data structures.

| Data Structure | Application |
|---|---|
| Dictionaries | To represent item records and contact requests. |
| Lists | To contain item and contact request dictionaries. |
| Strings | To represent different attributes, IDs, and search keywords. |
| JSON | For persistent, local storage of data. |

Lists of dictionaries allow us to manipulate and search through the records easily. JSON also works well with lists of dictionaries for serialization.

### Data Relationships
Each item is assigned a unique identifier. Contact requests reference the corresponding item through its `item_ID`, avoiding unnecessary duplication of item information.

<p align="center">
  <img src="docs/screenshot/data.png" width="800" alt="ReFind Data Structure">
</p>

<p align="center">
  <em>Figure 3: Organisation of item records and contact requests.</em>
</p>

The diagram represents the logical relationship between records. The actual implementation uses JSON files rather than a relational database.

## Technologies Used

| Technology | Function |
|---|---|
| Python | Primary programming language |
| Tkinter | Creation of graphical user interface |
| ttk | Creation of styled interface widgets and contact request table |
| Pillow | Image manipulation and presentation |
| JSON | Local, persistent data storage |
| Datetime | Processing and validation of dates |
| Unittest | Automation of unit tests |
| Unittest.mock | Creation of test doubles to mock dependencies |
| Tempfile | Temporary file generation during unit testing |
| Git | Version control system |
| GitHub | Code repository and project tracking tool |
| Visual Studio Code | Integrated development environment |
| Mermaid | Diagram tool to illustrate application architecture and data model |

---

## Installation and Setup

### Prerequisites

The application was developed and tested in the following environment:

- Python 3.15.2
- Pillow 13.0.0
- Tkinter
- Windows 11
- Visual Studio Code

Git is required if cloning the repository using the command line.

### 1. Clone the Repository

```bash
git clone https://github.com/SadiaAfroze201/ReFind-what-Was-Lost.git
```

### 2. Navigate to the Project Directory

```bash
cd ReFind-what-Was-Lost
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

For Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Verify Tkinter Installation

```bash
python -m tkinter
```

If you have Tkinter installed correctly, a small window will open up.

> Pillow is installed through requirements.txt. Python comes with JSON, datetime, unittest, and tempfile pre-installed. Installation of Tkinter on the other hand can be on a case by case basis.

---
## How to Run the Application
First, open up the terminal in the root of the project and then activate your virtual environment.

### Run the CLI Version

```bash
python -m src.cli.main
```

Users access the application using several numbered menus. They allow the user to add and view lost and found items, as well as handle requests for contact. Users can also exit the program through these menus.

### Run the GUI Version

```bash
python -m src.gui.main
```

The graphical application shows the dashboard upon opening. Users can then view the list of lost items, found items, and contact requests, from the sidebar.

> Both of these interfaces read and write from the same JSON file. Anything that is saved using either of the interfaces can be viewed in the other interface as long as that record is reloaded.


## Data Storage

ReFind uses JSON files rather than a database to maintain persistent local records.

| File | Purpose |
|---|---|
| `data/items.json` | Stores lost and found item records. |
| `data/requests.json` | Stores contact requests, statuses and replies. |

### Example Item Record

```json
{
    "item_ID": "L001",
    "item_type": "lost",
    "item_name": "Wallet",
    "category": "Accessories",
    "color": "Brown",
    "brand": "Example Brand",
    "location": "University Library",
    "date": "2026-11-26",
    "description": "Brown leather wallet",
    "photo": null,
    "status": "Lost"
}
```

### Example Contact Request

```json
{
    "req_id": "R001",
    "item_ID": "L001",
    "requester_name": "Example User",
    "requester_contact": "user@example.com",
    "message": "I may have found this item.",
    "status": "Pending",
    "response": ""
}
```

The repository contains sample data to use for testing and evaluation purposes.
Any records that you save will be accessible after restarting the application.

>Privacy Notice: ReFind is an academic prototype. Contact details are not encrypted, and will be stored on your local machine. Please use fictional data for any evaluations of this system.
---

## Testing
We used both automated unit tests and manual user interface testing for ReFind.Normal, boundary, and error cases were covered in the automated tests for each of the four main components of the application.When applicable, mock objects and temporary directories were used to isolate the tests from the actual data of the application.

| Test Module | Total Tests | Passed | Failed |
|---|---:|---:|---:|
| `test_item_manager.py` | 29 | 29 | 0 |
| `test_item_search.py` | 29 | 29 | 0 |
| `test_request_manager.py` | 20 | 20 | 0 |
| `test_storage.py` | 14 | 14 | 0 |
| **Total** | **92** | **92** | **0** |

All 92 automated unit tests passed during the combined test execution.

### Test Coverage Areas

| Module | Tested Functionality |
|---|---|
| Item Management | ID generation, item creation, registration, validation, modification, deletion and status updates. |
| Item Search | Individual and combined searches, partial matching, case-insensitive searching and empty inputs. |
| Contact Requests | Request creation, ID generation, retrieval, acceptance, rejection and replies. |
| Data Storage | Saving, loading, overwriting, missing files, empty records and invalid JSON syntax. |

### Run the Complete Test Suite

```bash
python -m unittest discover -s tests -v
```

### Run Individual Test Modules

```bash
python -m unittest discover -s tests -p "test_item_manager.py" -v
```

```bash
python -m unittest discover -s tests -p "test_item_search.py" -v
```

```bash
python -m unittest discover -s tests -p "test_request_manager.py" -v
```

```bash
python -m unittest discover -s tests -p "test_storage.py" -v
```

### Test Results Screenshot

<p align="center">
  <img src="docs/screenshot/08_test_results.png" width="900" alt="Automated Unit Test Results">
</p>

### Manual Testing
I verified proper interaction and integration of application components using manual testing methods.

| CLI Testing | GUI Testing |
|---|---|
| Menu navigation | Sidebar navigation |
| Item registration | Registration forms |
| Input validation | Input validation |
| Individual and combined searching | Multi-word searching |
| Viewing lost and found records | Item card display |
| Contact request creation | Contact request creation |
| Contact request management | Contact request management |
| Data persistence | Data persistence |
| | Image selection and display |
| | Pagination |
| | Dynamic dashboard updates |

Some tests were performed several times during development to test corrections.

### Testing Observations
There are some aspects of the application which could be improved:
- It is not possible to determine from search feedback whether there are no items to list, or if the search produced no results.
- While items may be successfully serialized to JSON, some elements required by the application may still be missing.
- GUI elements are not fully evaluated by unit tests.
- Large scale tests of performance, security and usability have not been conducted.

All automated tests passing verifies that functionality was executed correctly; however, this is not an absolute indication that the application as a whole is defect free.

## Challenges Faced

<summary><strong>Project Planning and Time Management</strong></summary>
While designing ReFind I ran into some issues of both a technical and non-technical nature. Managing my time was definitely the most difficult. Developing the GUI took up a lot of time as well as debugging and testing.I had other projects for school as well as more technical writing so I had to make the project smaller and simpler in order to complete the core aspects of the software.

<summary><strong>Modular Architecture and GUI Development</strong></summary>
I first found it difficult to organize the project as a whole and link the center logic to the two front ends.The GUI presented other problems. Specifically with Tkinter, things such as managing scroll bars and implementing nav cards with pagination caused quite a few problems. It was also difficult to update the dashboard of each interface after the database was updated with a new entry.Because of this I better learned how to structure logic of the program to separate GUI logic from other functionality.

<summary><strong>Debugging and Search Implementation</strong></summary>
In the process of development I ran into issues such as ‘NameError’, ‘TclError’ and several issues pertaining to variable scope and other small typos.Search functionality involved partial and case insensitive matching and some combination searches as well.My experience with JSON files expanded my knowledge of persistent data and the reason for keeping files in the same format.

<summary><strong>Git, GitHub and Version Control</strong></summary>
As I was learning the basics of Git and GitHub, creating and merging branches as well as resolving issues with versions on both local and remote repositories were quite frustrating.On top of that, the project’s directory was synced to OneDrive which would periodically cause errors with Git as it would try to delete and/or update different files.I now appreciate the need to manage ones repository properly and to create commits on a regular basis.

<summary><strong>Scope Management and Development Decisions</strong></summary>
While designing ReFind, I thought of many features that would enhance the project. However, adding each feature further complicated the overall scope of the project.With the due date of this assignment approaching fast, I reduced the scope of my project and reverted back to an earlier, more stable version of the app. This forced me to review my development decisions and rerun many of my test cases.While tedious, this exercise showed me that developers must always find a balance between stability and time of development.

---

## Current Limitations
At present, ReFind is fully operational as a research tool but has many restrictions.
- There are still some differences between the GUI and CLI.
- No interfaces exist to delete or update items.
- Item searching has to be done manually in order to establish a match.
- The counter which shows successful item matches is not linked to the actual status of the item.
- Contact requests and answers are saved on the user’s computer.
- Users are not notified of match requests.
- No login credentials are required to use the system.
- Information which can easily lead to identification of the user is stored on the system with no encryption.
- Local system path of an item’s picture is saved.
- Use of JSON as storage means the system is not capable of being scaled up to accommodate many users.
- Not linked to any cloud database and synchronisation of user’s account on different machines is not possible.
- Validation of data record, JSON and input values is insufficient.
- No automated tests for the user interface.
- No testing of system performance with large data.
- Security and usability evaluation is incomplete.

---

## Improvements To Be Made In The Future

| Improvement | Expected Outcome |
|---|---|
| Interface Consistency | Make similar features accessible on both interfaces. |
| Automatic Matching of Items | Find other potentially matching items using similarity based algorithms. |
| User Authentication | Implement a process to check user identity to control access. |
| Recovery Workflow of Items | Add ability to change, remove, update status of, and manage return of items. |
| Better Search | Add synonym and spelling check to searching. |
| Messaging on the fly | Allow users to communicate with each other directly in real time. |
| Notifications | Let users know about potential matches and requests for feedback. |
| Integration with Databases | Management of items in various databases. |
| Safe Storage of Images | Store images on the server rather than the user’s local machine. |
| Increase protection of user data | Enhanced protection of user privacy and information. |
| Deploy on the cloud | Allow system access on multiple devices. |
| More Testing | Perform testing on more elements of the system. |

Implementing these features on ReFind will expand the usability of the app within the university setting.

---

## Version Control

The source code of ReFind was stored and updated using Git and GitHub.Using Gits feature branches, different parts of the project were developed in parallel and then merged.

The following were also used in the development process of ReFind:

- Incremental commits.
- Feature-based branches.
- Pull requests and branch merging.
- GitHub issues for development tasks.
- Repository organisation and documentation.
- Tracking and resolving development problems.

### Branching Strategy

```mermaid
flowchart TD
    M[main]

    M --> B1[feature/tkinter-gui]
    M --> B2[feature/found-items-page]
    M --> B3[feature/gui-item-registration]
    M --> B4[feature/contact-requests]

    B1 --> PR1[Pull Request]
    B2 --> PR2[Pull Request]
    B3 --> PR3[Pull Request]
    B4 --> PR4[Pull Request]

    PR1 --> F[Integration into main]
    PR2 --> F
    PR3 --> F
    PR4 --> F
```

This diagram shows feature-based development as opposed to the chronological sequence of Git commits.

### Repository Resources

- [Commit History](https://github.com/SadiaAfroze201/ReFind-what-Was-Lost/commits/main/)
- [Branches](https://github.com/SadiaAfroze201/ReFind-what-Was-Lost/branches)
- [Pull Requests](https://github.com/SadiaAfroze201/ReFind-what-Was-Lost/pulls)
- [Issues](https://github.com/SadiaAfroze201/ReFind-what-Was-Lost/issues)
- [Releases](https://github.com/SadiaAfroze201/ReFind-what-Was-Lost/releases)

---

## Documentation and References

The following official documentation resources supported the development and testing of ReFind.

- [Python Data Structures](https://docs.python.org/3/tutorial/datastructures.html)
- [Python JSON Documentation](https://docs.python.org/3/library/json.html)
- [Tkinter Documentation](https://docs.python.org/3/library/tkinter.html)
- [Pillow ImageTk Documentation](https://pillow.readthedocs.io/en/stable/reference/ImageTk.html)
- [Python Unittest Documentation](https://docs.python.org/3/library/unittest.html)

---

## GenAI Acknowledgement

As I worked on ReFind, I  used OpenAI’s ChatGPT as a resource to further learn some of the aspects of programming, software development, and project management that were newer to me.
During the planning stage of the project, ChatGPT helped me brainstorm many potential strategies for laying out the program and structure of the application. For instance, I used ChatGPT to determine the effectiveness of lists versus dictionaries for item storage, and the appropriateness of JSON for saving persistent data.
During development, I used ChatGPT to help identify and understand programming errors, including Tkinter TclError, NameError and minor typographical errors that were difficult to identify manually. I also used the tool to find more details on functions, validating, and areas of potential improvement. I asked ChatGPT about git and GitHub practices such as creating and merging branches, resolving conflicts, and committing changes.When developing test cases for automated unit tests, I used ChatGPT to provide suggestions for boundary and invalid values, in addition to general test scenarios.I asked ChatGPT to review my draft technical report and provide feedback to improve logic and clarity of technical details, grammar, and sentence structure. I asked ChatGPT to find places in my draft where further explanation may be required to adequately convey the details of the technical concepts. I also used ChatGPT to help create LaTeX code for diagrams which describe data structures, algorithms, and modular design of the application.

---

## Developer

<p align="center">
  <img src="https://img.shields.io/badge/Developer-Sadia%20Afroze%20Zafrin-7952B3?style=for-the-badge" alt="Developer">
</p>

<p align="center">
  <strong>Sadia Afroze Zafrin</strong><br>
  MSc Artificial Intelligence and Data Science<br>
  Keele University
</p>

| Academic Information | Details |
|---|---|
| University | Keele University |
| School | School of Computer Science and Mathematics |
| Programme | MSc Artificial Intelligence and Data Science |
| Module | CSC-44102 |
| Module Title | Foundations of Programming and Software Engineering |
| Academic Year | 2026-2027 |

<p align="center">
  <a href="https://github.com/SadiaAfroze201">
    <img src="https://img.shields.io/badge/GitHub-SadiaAfroze201-181717?style=for-the-badge&logo=github" alt="GitHub Profile">
  </a>
</p>

---

<p align="center">
  <img src="assets/ReFind%20Logo.png" width="80" alt="ReFind Logo">
</p>

<p align="center">
  <strong>ReFind - What Was Lost</strong><br>
  A software engineering project developed at Keele University.
</p>

<p align="center">
  <a href="#refind---what-was-lost">Back to Top</a>
</p>