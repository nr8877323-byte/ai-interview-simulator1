QUESTION_BANK = {
    "hr": {
        "easy": [
            {
                "category": "HR",
                "prompt": "Tell me about yourself.",
                "expected_keywords": ["student", "skills", "project", "goal"],
                "sample_answer": "A strong answer should introduce your background, skills, projects, and career goal."
            },
            {
                "category": "HR",
                "prompt": "What are your strengths?",
                "expected_keywords": ["teamwork", "communication", "problem", "learning"],
                "sample_answer": "A strong answer should mention strengths with one real example."
            },
            {
                "category": "HR",
                "prompt": "Why do you want this role?",
                "expected_keywords": ["interest", "skills", "career", "growth"],
                "sample_answer": "A strong answer should connect your interest, skills, and future growth."
            }
        ],
        "medium": [
            {
                "category": "HR",
                "prompt": "Why should we hire you for this role?",
                "expected_keywords": ["skills", "value", "team", "growth"],
                "sample_answer": "A strong answer should explain what value you bring to the company."
            },
            {
                "category": "HR",
                "prompt": "Describe a challenging situation in a project and how you solved it.",
                "expected_keywords": ["challenge", "solution", "team", "result"],
                "sample_answer": "A strong answer should explain the challenge, your action, and the final result."
            },
            {
                "category": "HR",
                "prompt": "How do you handle pressure or deadlines?",
                "expected_keywords": ["planning", "time", "priority", "calm"],
                "sample_answer": "A strong answer should mention planning, prioritization, and staying calm."
            }
        ],
        "hard": [
            {
                "category": "HR",
                "prompt": "Tell me about a time you disagreed with a teammate. How did you handle it?",
                "expected_keywords": ["conflict", "communication", "solution", "team"],
                "sample_answer": "A strong answer should show maturity, communication, and teamwork."
            },
            {
                "category": "HR",
                "prompt": "Describe a failure and what you learned from it.",
                "expected_keywords": ["failure", "learning", "improve", "experience"],
                "sample_answer": "A strong answer should focus on learning and improvement, not excuses."
            }
        ]
    },

    "dbms": {
        "easy": [
            {
                "category": "DBMS",
                "prompt": "What is DBMS?",
                "expected_keywords": ["database", "manage", "data", "system"],
                "sample_answer": "A DBMS is software used to store, manage, and retrieve data efficiently."
            },
            {
                "category": "DBMS",
                "prompt": "What is a primary key?",
                "expected_keywords": ["unique", "record", "identifier", "table"],
                "sample_answer": "A primary key uniquely identifies each record in a table."
            },
            {
                "category": "DBMS",
                "prompt": "What is a foreign key?",
                "expected_keywords": ["relationship", "table", "reference", "key"],
                "sample_answer": "A foreign key creates a relationship between two tables."
            }
        ],
        "medium": [
            {
                "category": "DBMS",
                "prompt": "What is normalization in DBMS?",
                "expected_keywords": ["redundancy", "dependency", "table", "integrity"],
                "sample_answer": "Normalization organizes data to reduce redundancy and improve integrity."
            },
            {
                "category": "DBMS",
                "prompt": "What is the difference between SQL and NoSQL?",
                "expected_keywords": ["relational", "schema", "structured", "scalable"],
                "sample_answer": "SQL uses relational tables and fixed schemas, while NoSQL is more flexible and scalable."
            },
            {
                "category": "DBMS",
                "prompt": "What is indexing and why is it used?",
                "expected_keywords": ["search", "speed", "query", "performance"],
                "sample_answer": "Indexing improves query performance by speeding up data search."
            }
        ],
        "hard": [
            {
                "category": "DBMS",
                "prompt": "When would you denormalize a database?",
                "expected_keywords": ["performance", "query", "redundancy", "read"],
                "sample_answer": "Denormalization may be used to improve performance in read-heavy systems."
            },
            {
                "category": "DBMS",
                "prompt": "Explain ACID properties in DBMS.",
                "expected_keywords": ["atomicity", "consistency", "isolation", "durability"],
                "sample_answer": "ACID ensures reliable and consistent transactions in a database."
            }
        ]
    },

    "oop": {
        "easy": [
            {
                "category": "OOP",
                "prompt": "What is object-oriented programming?",
                "expected_keywords": ["object", "class", "data", "method"],
                "sample_answer": "OOP is a programming paradigm based on objects that contain data and behavior."
            },
            {
                "category": "OOP",
                "prompt": "What is a class and an object?",
                "expected_keywords": ["blueprint", "instance", "class", "object"],
                "sample_answer": "A class is a blueprint, and an object is an instance of that class."
            }
        ],
        "medium": [
            {
                "category": "OOP",
                "prompt": "Explain inheritance.",
                "expected_keywords": ["parent", "child", "reuse", "class"],
                "sample_answer": "Inheritance allows a child class to reuse properties and methods of a parent class."
            },
            {
                "category": "OOP",
                "prompt": "What is polymorphism?",
                "expected_keywords": ["same", "behavior", "overriding", "oop"],
                "sample_answer": "Polymorphism allows the same interface to behave differently in different situations."
            },
            {
                "category": "OOP",
                "prompt": "What is encapsulation?",
                "expected_keywords": ["data", "hide", "access", "control"],
                "sample_answer": "Encapsulation means hiding internal data and controlling access through methods."
            }
        ],
        "hard": [
            {
                "category": "OOP",
                "prompt": "What is abstraction and how is it different from encapsulation?",
                "expected_keywords": ["abstraction", "encapsulation", "hide", "implementation"],
                "sample_answer": "Abstraction hides implementation details, while encapsulation hides data access."
            },
            {
                "category": "OOP",
                "prompt": "Give a real-world example using inheritance and polymorphism together.",
                "expected_keywords": ["inheritance", "polymorphism", "class", "example"],
                "sample_answer": "A strong answer should show a parent-child class example with method overriding."
            }
        ]
    },

    "os": {
        "easy": [
            {
                "category": "OS",
                "prompt": "What is an operating system?",
                "expected_keywords": ["hardware", "software", "resources", "interface"],
                "sample_answer": "An operating system manages hardware resources and acts as an interface between users and the computer."
            },
            {
                "category": "OS",
                "prompt": "What is a process?",
                "expected_keywords": ["program", "execution", "memory", "state"],
                "sample_answer": "A process is a program in execution with its own memory and state."
            }
        ],
        "medium": [
            {
                "category": "OS",
                "prompt": "What is the difference between a process and a thread?",
                "expected_keywords": ["process", "thread", "memory", "execution"],
                "sample_answer": "A process has its own memory space, while threads share memory within a process."
            },
            {
                "category": "OS",
                "prompt": "What is deadlock?",
                "expected_keywords": ["waiting", "resources", "blocked", "process"],
                "sample_answer": "Deadlock happens when processes wait indefinitely for resources held by each other."
            },
            {
                "category": "OS",
                "prompt": "What is scheduling in OS?",
                "expected_keywords": ["cpu", "process", "priority", "execution"],
                "sample_answer": "Scheduling decides which process gets CPU time and when."
            }
        ],
        "hard": [
            {
                "category": "OS",
                "prompt": "Explain paging and segmentation.",
                "expected_keywords": ["memory", "paging", "segmentation", "management"],
                "sample_answer": "Paging divides memory into fixed-size blocks, while segmentation uses variable-sized logical parts."
            },
            {
                "category": "OS",
                "prompt": "How does virtual memory work?",
                "expected_keywords": ["memory", "disk", "ram", "virtual"],
                "sample_answer": "Virtual memory uses disk space as an extension of RAM to run larger programs."
            }
        ]
    },

    "cn": {
        "easy": [
            {
                "category": "CN",
                "prompt": "What is a computer network?",
                "expected_keywords": ["devices", "communication", "data", "connection"],
                "sample_answer": "A computer network is a group of connected devices that communicate and share data."
            },
            {
                "category": "CN",
                "prompt": "What is an IP address?",
                "expected_keywords": ["address", "network", "device", "identify"],
                "sample_answer": "An IP address uniquely identifies a device on a network."
            }
        ],
        "medium": [
            {
                "category": "CN",
                "prompt": "What is the difference between TCP and UDP?",
                "expected_keywords": ["tcp", "udp", "reliable", "connectionless"],
                "sample_answer": "TCP is reliable and connection-oriented, while UDP is faster and connectionless."
            },
            {
                "category": "CN",
                "prompt": "What happens when you type a URL in a browser?",
                "expected_keywords": ["dns", "request", "server", "response"],
                "sample_answer": "The browser performs DNS lookup, sends an HTTP request, gets a response, and renders the page."
            },
            {
                "category": "CN",
                "prompt": "What is DNS?",
                "expected_keywords": ["domain", "ip", "resolve", "name"],
                "sample_answer": "DNS converts domain names into IP addresses."
            }
        ],
        "hard": [
            {
                "category": "CN",
                "prompt": "Explain the OSI model.",
                "expected_keywords": ["layers", "network", "transport", "application"],
                "sample_answer": "The OSI model divides network communication into seven logical layers."
            },
            {
                "category": "CN",
                "prompt": "What is the difference between HTTP and HTTPS?",
                "expected_keywords": ["http", "https", "secure", "ssl"],
                "sample_answer": "HTTPS is the secure version of HTTP using encryption such as SSL/TLS."
            }
        ]
    },

    "dsa": {
        "easy": [
            {
                "category": "DSA",
                "prompt": "What is an array?",
                "expected_keywords": ["elements", "index", "contiguous", "memory"],
                "sample_answer": "An array stores elements of the same type in contiguous memory locations."
            },
            {
                "category": "DSA",
                "prompt": "What is a linked list?",
                "expected_keywords": ["node", "pointer", "next", "dynamic"],
                "sample_answer": "A linked list is a linear data structure made of nodes connected by pointers."
            }
        ],
        "medium": [
            {
                "category": "DSA",
                "prompt": "What is the difference between stack and queue?",
                "expected_keywords": ["lifo", "fifo", "stack", "queue"],
                "sample_answer": "Stack follows LIFO, while queue follows FIFO."
            },
            {
                "category": "DSA",
                "prompt": "What is a binary search tree?",
                "expected_keywords": ["left", "right", "root", "tree"],
                "sample_answer": "A BST is a tree where left child values are smaller and right child values are larger than the root."
            },
            {
                "category": "DSA",
                "prompt": "What is time complexity?",
                "expected_keywords": ["time", "algorithm", "input", "efficiency"],
                "sample_answer": "Time complexity describes how the running time of an algorithm grows with input size."
            }
        ],
        "hard": [
            {
                "category": "DSA",
                "prompt": "When would you use a hash table instead of a tree?",
                "expected_keywords": ["hash", "search", "order", "performance"],
                "sample_answer": "A hash table is useful for fast lookup, while trees are useful when sorted order is needed."
            },
            {
                "category": "DSA",
                "prompt": "Explain recursion and its advantages and disadvantages.",
                "expected_keywords": ["recursion", "function", "stack", "base"],
                "sample_answer": "Recursion solves problems by calling itself, but it can increase stack usage."
            }
        ]
    },

    "projects": {
        "easy": [
            {
                "category": "Project",
                "prompt": "Explain one project from your resume.",
                "expected_keywords": ["project", "technology", "role", "goal"],
                "sample_answer": "A strong answer should explain the project goal, your role, and technologies used."
            },
            {
                "category": "Project",
                "prompt": "What technologies did you use in your project and why?",
                "expected_keywords": ["technology", "reason", "project", "use"],
                "sample_answer": "A strong answer should explain tools chosen and the reason behind them."
            }
        ],
        "medium": [
            {
                "category": "Project",
                "prompt": "What was your exact contribution in the project?",
                "expected_keywords": ["role", "contribution", "team", "responsibility"],
                "sample_answer": "A strong answer should clearly separate your work from the team's work."
            },
            {
                "category": "Project",
                "prompt": "What challenge did you face in your project and how did you solve it?",
                "expected_keywords": ["challenge", "solution", "project", "result"],
                "sample_answer": "A strong answer should explain the issue, your solution, and the outcome."
            }
        ],
        "hard": [
            {
                "category": "Project",
                "prompt": "If you had to redesign your project, what would you improve?",
                "expected_keywords": ["improve", "design", "scalability", "performance"],
                "sample_answer": "A strong answer should show reflection, scalability thinking, and improvement ideas."
            },
            {
                "category": "Project",
                "prompt": "How would you scale your project for 10,000 users?",
                "expected_keywords": ["scale", "database", "performance", "server"],
                "sample_answer": "A strong answer should mention caching, database optimization, better architecture, and deployment."
            }
        ]
    },

    "behavioral": {
        "easy": [
            {
                "category": "Behavioral",
                "prompt": "Tell me about a time you worked in a team.",
                "expected_keywords": ["team", "communication", "role", "result"],
                "sample_answer": "A strong answer should explain your role in the team and the outcome."
            }
        ],
        "medium": [
            {
                "category": "Behavioral",
                "prompt": "Tell me about a time you had to learn something quickly.",
                "expected_keywords": ["learn", "quickly", "effort", "result"],
                "sample_answer": "A strong answer should explain how you learned quickly and applied it."
            },
            {
                "category": "Behavioral",
                "prompt": "Describe a time you made a mistake and how you handled it.",
                "expected_keywords": ["mistake", "learn", "fix", "responsibility"],
                "sample_answer": "A strong answer should show honesty, responsibility, and learning."
            }
        ],
        "hard": [
            {
                "category": "Behavioral",
                "prompt": "Tell me about a time you led a team or took initiative.",
                "expected_keywords": ["lead", "initiative", "team", "result"],
                "sample_answer": "A strong answer should show leadership, initiative, and measurable impact."
            }
        ]
    }
}
