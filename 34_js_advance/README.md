# Module 34: Advanced JavaScript

> From "I know JavaScript syntax" to "I can build and structure real applications with it."

This module sits between **Module 28 (JavaScript Basics)** and the React module that comes next. It is the bridge from foundational JavaScript to the kind of JavaScript you will actually write in React, Node.js, Express, MERN, PERN, and Next.js projects.

---

## Table of Contents

1. [Module Introduction](#1-module-introduction)
2. [Why Advanced JavaScript Matters](#2-why-advanced-javascript-matters)
3. [Main Video Learning Resource](#3-main-video-learning-resource)
4. [Clickable Video Chapter Roadmap](#4-clickable-video-chapter-roadmap)
5. [Core Concepts, Explained with Code](#5-core-concepts-explained-with-code)
6. [JavaScript Design Patterns](#6-javascript-design-patterns)
7. [JavaScript Performance Optimization](#7-javascript-performance-optimization)
8. [Architecture and Code Organization](#8-architecture-and-code-organization)
9. [Browser Internals: Call Stack, Web APIs, Event Loop](#9-browser-internals-call-stack-web-apis-and-the-event-loop)
10. [Practical Coding Exercises](#10-practical-coding-exercises)
11. [Hands-On JavaScript Projects](#11-hands-on-javascript-projects)
12. [Interview Preparation](#12-interview-preparation)
13. [Completion Checklist](#13-completion-checklist)
14. [What's Next: React](#14-whats-next-react)

---

## 1. Module Introduction

Let me be upfront about what this module is **not**: it is not another 10-hour written JavaScript course.

There is already an excellent, free, well-taught Advanced JavaScript video on YouTube. Spending one or two more weeks rewriting it as a text course would help nobody. It would just be the same content with more Markdown.

> We don't need to spend two weeks reinventing a course that is already sitting on YouTube. We need to spend that time writing JavaScript and breaking things until we understand why they broke.

So this module works differently:

| What a video usually gives you | What this README gives you |
| --- | --- |
| Explanation of concepts | A structured roadmap of what to watch and in what order |
| Live coding by the instructor | Short, runnable examples you can paste into a file and modify |
| "This is how it works" | "This is why professionals use it, and where it breaks" |
| Practice if you pause and try | Exercises, five progressive projects, and a final project |

**How to use this module**

1. Watch a section of the video.
2. Read the matching section here for the "why", the pitfalls, and a second explanation.
3. Type the examples yourself. Do not copy-paste. Then change them until they break.
4. Do the exercises.
5. Build the projects. This is where most of the learning happens.

The purpose of this repository is direction, practical implementation, and a structured path. It is not to duplicate every free resource on the internet.

**Prerequisites:** Module 27 (HTML/CSS) and Module 28 (JavaScript Basics). You should be comfortable with variables, functions, arrays, objects, loops, DOM selection, and basic events. You do not need to repeat Python, ML, or AI modules here. This module is purely about JavaScript and the browser.

**Folder name note:** in my local copy this folder is named `34_js_advance`. Use whichever name your repository uses. Just keep the README inside it.

---

## 2. Why Advanced JavaScript Matters

### What changes at the "advanced" level

Basic JavaScript is about making things work. Advanced JavaScript is about making them work **predictably, at scale, and without surprises**.

When you open a React codebase, you will run into:

- Closures everywhere (every hook is built on them)
- `this` confusion if you touch classes or older libraries
- Promises and `async/await` for every API call
- Debouncing for search boxes
- Observer-style patterns in state libraries and event systems
- ES modules to split code into files
- Performance problems caused by unnecessary work in the browser

React is **not a replacement for JavaScript**. It is a library written in JavaScript, used with JavaScript, and debugged with JavaScript. If your fundamentals are shaky, you will be copy-pasting hooks without understanding why your component re-renders or why your state is stale. Stale state is, very often, a closure problem.

### The honest job-market view

I want to talk to you the way I would talk to a fellow learner, not like a career brochure.

The software market has changed. It increasingly rewards people who can **deliver working products**, not just people who know isolated technologies. A developer who can:

- understand a requirement,
- build a frontend,
- connect APIs,
- write backend logic,
- work with a database,
- handle authentication,
- and deploy it

has a skill set that is genuinely valuable, because they can take an idea from nothing to something a real person can use.

This matters even more in AI engineering. Knowing Python, machine learning, deep learning, LangChain, LangGraph, RAG, and agents is a strong foundation, and you have built that through earlier modules. But a real AI product also needs an interface, APIs, a database, authentication, deployment, and a decent user experience. A RAG pipeline that only runs in a notebook is a demo. A RAG pipeline behind a clean UI with login, history, and error handling is a product.

Companies and clients often need someone who can turn an idea into a working product, not just implement one isolated component.

**Now the realistic part.** Please read this carefully:

- Technical knowledge alone does not guarantee a job. Nothing in this repository does.
- Projects, problem-solving, communication, practical experience, and interview preparation all matter, and they matter a lot.
- Knowing a framework without its fundamentals creates a ceiling. You will hit it the first time something behaves strangely and you cannot explain why.
- Strong JavaScript fundamentals make React and Node.js noticeably easier to learn.
- Being able to build end to end makes you more useful in a real team, even if your job title says "AI engineer" and not "full-stack developer."

Finishing AI Zero to Hero gives you a substantial foundation for pursuing AI engineering opportunities. It is a foundation, not a guarantee. You still need to keep building, keep practicing, and tailor your skills to the roles you actually want.

---

## 3. Main Video Learning Resource

| | |
| --- | --- |
| **Video** | [Advanced JavaScript (Sheryians Coding School)](https://www.youtube.com/watch?v=GVdBPJzmwQg&list=PLbtI3_MArDOnNvk8CCCSR01CQ8B8iNh-A&index=4) |
| **Channel** | [Sheryians Coding School](https://www.youtube.com/@sheryians) |
| **Playlist position** | Item 4 in the linked playlist |
| **Language** | Check the video; it is taught in the style of the channel |

> **Honesty note:** the chapter timestamps and topic lists below were supplied to me as study material. I have not claimed to verify the video's content beyond those chapter titles. Where a chapter title tells you *what* is covered, I explain the underlying JavaScript concept independently, and you should confirm the video's approach by watching it.

### A recommendation I genuinely want to make

One recommendation I genuinely want to make is **Sheryians Coding School**. These guys are among the OGs when it comes to teaching web development. Their content has played a major role in my learning journey.

Honestly, a huge part of my learning journey has been possible because of Sheryians, by God's will. I am not affiliated with them, they don't know me personally, and this isn't a paid promotion. I am recommending them because I genuinely appreciate the quality of their teaching.

If you are serious about web development, subscribe to their YouTube channel and follow their social pages. Explore their content and make use of the free resources they provide.

**Channel:** https://www.youtube.com/@sheryians

---

## 4. Clickable Video Chapter Roadmap

### 4.1 Core topics list

This is the high-level list of topics that an Advanced JavaScript path should cover. **These were supplied without timestamps.**

| # | Topic | Where it is covered in this README |
| --- | --- | --- |
| 1 | Scope | [5.1](#51-scope-and-execution-context) |
| 2 | Execution Context | [5.1](#51-scope-and-execution-context) |
| 3 | Closures | [5.2](#52-closures) |
| 4 | The `this` keyword | [5.3](#53-the-this-keyword-call-apply-bind) |
| 5 | Object-Oriented JavaScript | [5.4](#54-prototypes-classes-and-encapsulation) |
| 6 | Callbacks | [5.5](#55-callbacks-promises-and-asyncawait) |
| 7 | Promises | [5.5](#55-callbacks-promises-and-asyncawait) |
| 8 | Async/Await | [5.5](#55-callbacks-promises-and-asyncawait) |
| 9 | Fetch API | [5.6](#56-fetch-api-and-http-basics) |
| 10 | HTTP Basics | [5.6](#56-fetch-api-and-http-basics) |

### 4.2 Detailed video chapters (timestamped)

These timestamps are preserved exactly as supplied. Click one to jump to that point in the video.

#### Design Patterns in JavaScript

| Time | Chapter | README section |
| --- | --- | --- |
| [00:00](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=0s) | Introduction and Overview | |
| [03:35](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=215s) | Design Patterns Introduction | [6](#6-javascript-design-patterns) |
| [04:26](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=266s) | Why Learn Design Patterns? | [6](#6-javascript-design-patterns) |
| [07:50](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=470s) | Module Pattern | [6.1](#61-module-pattern-and-iife) |
| [09:35](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=575s) | Creating IIFE | [6.1](#61-module-pattern-and-iife) |
| [11:14](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=674s) | Module Pattern Implementation | [6.1](#61-module-pattern-and-iife) |
| [16:44](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=1004s) | Revealing Module Pattern | [6.2](#62-revealing-module-pattern) |
| [19:01](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=1141s) | Factory Function Pattern | [6.3](#63-factory-functions) |
| [21:18](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=1278s) | Factory Function Implementation | [6.3](#63-factory-functions) |
| [29:42](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=1782s) | Observer Pattern | [6.4](#64-observer-pattern) |
| [30:24](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=1824s) | Observer Pattern Implementation | [6.4](#64-observer-pattern) |

#### Performance Optimization

| Time | Chapter | README section |
| --- | --- | --- |
| [45:03](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=2703s) | Performance Optimization Introduction | [7](#7-javascript-performance-optimization) |
| [46:37](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=2797s) | Debouncing and Throttling | [7.1](#71-debouncing-and-throttling) |
| [47:34](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=2854s) | Debouncing Explanation | [7.1](#71-debouncing-and-throttling) |
| [49:27](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=2967s) | Throttling Explanation | [7.1](#71-debouncing-and-throttling) |
| [51:39](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=3099s) | Debouncing Implementation | [7.1](#71-debouncing-and-throttling) |
| [1:18:44](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=4724s) | Throttling Implementation | [7.1](#71-debouncing-and-throttling) |
| [1:29:09](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=5349s) | Lazy Loading Images | [7.2](#72-lazy-loading-and-intersection-observer) |
| [1:31:48](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=5508s) | Intersection Observer API | [7.2](#72-lazy-loading-and-intersection-observer) |
| [1:46:07](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=6367s) | Code Splitting with Dynamic Import | [7.3](#73-code-splitting-with-dynamic-import) |
| [1:53:05](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=6785s) | Avoiding Unnecessary Reflows and Repaints | [7.4](#74-reflows-repaints-and-documentfragment) |
| [1:56:40](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=7000s) | Document Fragment | [7.4](#74-reflows-repaints-and-documentfragment) |
| [1:59:28](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=7168s) | Memory Leaks: Timers and Event Listeners | [7.5](#75-memory-leaks-timers-and-event-listeners) |

#### Advanced Topics and Architecture

| Time | Chapter | README section |
| --- | --- | --- |
| [2:03:35](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=7415s) | Advanced Topics Introduction | [8](#8-architecture-and-code-organization) |
| [2:05:10](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=7510s) | Separation of Concerns | [8.1](#81-separation-of-concerns) |
| [2:06:49](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=7609s) | DOM vs Logic Separation | [8.1](#81-separation-of-concerns) |
| [2:11:10](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=7870s) | Custom Utilities | [8.2](#82-custom-utilities-map-filter-reduce) |
| [2:12:15](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=7935s) | Building a Custom Map Function | [8.2](#82-custom-utilities-map-filter-reduce) |
| [2:18:25](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=8305s) | Deep Clone | [8.3](#83-shallow-clone-vs-deep-clone) |
| [2:19:28](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=8368s) | How JavaScript Works in the Browser | [9](#9-browser-internals-call-stack-web-apis-and-the-event-loop) |
| [2:20:19](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=8419s) | Call Stack | [9.1](#91-call-stack) |
| [2:25:24](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=8724s) | Web APIs | [9.2](#92-web-apis-and-the-event-loop) |
| [2:29:03](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=8943s) | Event Loop | [9.2](#92-web-apis-and-the-event-loop) |
| [2:32:13](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=9133s) | Synchronous vs Asynchronous | [9.2](#92-web-apis-and-the-event-loop) |
| [2:33:32](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=9212s) | Task Queue and Event Loop | [9.3](#93-microtasks-vs-macrotasks) |

#### Interview Preparation

| Time | Chapter | README section |
| --- | --- | --- |
| [2:35:21](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=9321s) | Interview Preparation Introduction | [12](#12-interview-preparation) |
| [2:36:25](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=9385s) | Website Performance Metrics | [12.3](#123-website-performance-metrics) |

### 4.3 Inconsistencies you should know about

The two sets of information I was given do **not** line up perfectly, and I would rather flag that than hide it:

1. **The core topics list has no timestamps, and the detailed chapters don't contain those topics.** Scope, Execution Context, Closures, `this`, OOP, Callbacks, Promises, Async/Await, Fetch, and HTTP Basics do not appear anywhere in the timestamped chapter list. The chapter list starts with "Design Patterns" and moves through performance, architecture, browser internals, and interviews. The most likely explanation is that the core topics come from earlier parts of the playlist (the playlist has multiple parts) or from the video description, while the timestamps belong to this specific video. **I have not verified this.** Check the playlist and the video description yourself.
2. **The first chapter is "Introduction and Overview" at 00:00, but the first design pattern chapter only starts at 03:35.** That is fine, it is just a 3.5-minute intro, but it suggests the video was designed to start from design patterns, not from scope and closures.
3. **There is an unlabeled gap between 30:24 (Observer Pattern Implementation) and 45:03 (Performance Optimization Introduction).** That is roughly 14 minutes with no chapter marker. It may be a long Observer implementation or an unlisted topic. Watch it rather than skipping.
4. **Some chapters are very long.** Debouncing Implementation (51:39) to Throttling Implementation (1:18:44) is about 27 minutes. Expect live coding and debugging in there.
5. **Some chapters are very short.** Deep Clone (2:18:25) to How JavaScript Works in the Browser (2:19:28) is about one minute, so it is probably a brief mention. That is why section 8.3 here covers cloning properly.

I converted every displayed timestamp to seconds and cross-checked it against the `t=` value in each link. They are consistent.

### 4.4 Suggested study order

If you are working through everything, here is the order I would suggest:

```mermaid
flowchart LR
    A["Core topics: scope, closures, this, OOP, async, fetch"] --> B["Design patterns"]
    B --> C["Performance optimization"]
    C --> D["Architecture and separation of concerns"]
    D --> E["Browser internals and event loop"]
    E --> F["Interview prep"]
    F --> G["Final project"]
```

If you already know the core topics from Module 28, still skim section 5 here. Closures and `this` are the two that most people think they know and do not.

---

## 5. Core Concepts, Explained with Code

For each concept: **what it is, why it matters, the code, what the code does, a real-world use, and common mistakes.** Run every example in a file with `node file.js`, or in the browser console.

### 5.1 Scope and Execution Context

**What it is.**
*Scope* decides where a variable can be accessed. JavaScript has global scope, function scope, and block scope (`let` and `const`). *Lexical scope* means a function can access variables from where it was **written**, not where it was **called**.

An *execution context* is the environment JavaScript creates to run code. There is a global one, and each function call creates a new one. Each context has a variable environment and a reference to its outer environment. That reference is what forms the **scope chain**.

**Why it matters.** Almost every confusing "why is this undefined" bug comes back to scope or hoisting.

```javascript
const globalName = "global";

function outer() {
  const outerName = "outer";

  function inner() {
    const innerName = "inner";
    console.log(innerName);  // found in inner's own scope
    console.log(outerName);  // found by walking up one level
    console.log(globalName); // found by walking up two levels
  }

  inner();
}

outer();
```

**Explanation.** When `inner` needs `outerName`, JavaScript looks in `inner`'s scope first, then in `outer`'s, then in the global scope. It stops at the first match. That lookup path is the scope chain.

```mermaid
flowchart TB
    G["Global Execution Context<br/>globalName"] --> O["outer Execution Context<br/>outerName"]
    O --> I["inner Execution Context<br/>innerName"]
    I -. "looks up if not found" .-> O
    O -. "looks up if not found" .-> G
```

**Hoisting, briefly.** Declarations are processed before code runs, but not in the same way:

```javascript
console.log(a); // undefined (var is hoisted and initialised as undefined)
var a = 1;

// console.log(b); // ReferenceError: Cannot access 'b' before initialization
let b = 2;

sayHi(); // works: function declarations are fully hoisted
function sayHi() { console.log("hi"); }
```

`let` and `const` are hoisted too, but they sit in the "temporal dead zone" until their line runs.

**Real-world use.** Understanding the scope chain is how you debug "why does my callback see the wrong value" problems in event handlers and loops.

**Common mistakes**

- Using `var` inside loops and expecting block scope.
- Accidentally creating globals by assigning to an undeclared variable (non-strict mode).
- Shadowing a variable (`let x` inside a block hides the outer `x`) and then wondering why the outer one did not change.

---

### 5.2 Closures

**What it is.** A closure is a function that remembers the variables from the scope where it was created, even after that outer function has finished running.

**Why developers use it.** Private state, factories, callbacks that need context, memoization, debounce and throttle, React hooks. Closures are not an advanced trick. They are the mechanism behind a huge amount of everyday code.

```javascript
function createCounter(start = 0) {
  let count = start; // private: nothing outside can touch this directly

  return {
    increment() { count += 1; return count; },
    decrement() { count -= 1; return count; },
    value() { return count; },
  };
}

const a = createCounter();
const b = createCounter(100);

a.increment();
a.increment();
b.decrement();

console.log(a.value()); // 2
console.log(b.value()); // 99
console.log(a.count);   // undefined: count is not a property
```

**Explanation.** `createCounter` finishes running, but `increment`, `decrement`, and `value` still hold a reference to its `count`. Each call to `createCounter` creates a **separate** `count`, which is why `a` and `b` do not interfere.

```mermaid
flowchart LR
    subgraph call1["createCounter call 1"]
        c1["count = 2"]
    end
    subgraph call2["createCounter call 2"]
        c2["count = 99"]
    end
    a["a.increment, a.value"] --> c1
    b["b.decrement, b.value"] --> c2
```

**Real-world use.** `useState` in React gives you state that persists between renders through closure-like mechanics. A debounced search function (section 7.1) stores its timer in a closure.

**The classic mistake: `var` in a loop**

```javascript
// Broken: prints 3, 3, 3
for (var i = 0; i < 3; i++) {
  setTimeout(() => console.log(i), 100);
}

// Fixed: let creates a new binding per iteration; prints 0, 1, 2
for (let j = 0; j < 3; j++) {
  setTimeout(() => console.log(j), 100);
}
```

With `var`, all three callbacks share **one** `i`, which is `3` by the time they run. With `let`, each iteration gets its own `j`.

**Other common mistakes**

- Closures holding onto large objects and preventing garbage collection (see 7.5).
- Forgetting that a closure captures the **variable**, not a snapshot of its value.

---

### 5.3 The `this` Keyword, `call`, `apply`, `bind`

**What it is.** `this` is decided by **how a function is called**, not where it is defined. (Arrow functions are the exception: they do not have their own `this`, they use the one from where they were written.)

**Why it matters.** Event handlers, class methods, and older library code all depend on it. Losing `this` is one of the most common JavaScript bugs.

```javascript
const user = {
  name: "Sara",
  greet() {
    return `Hi, I'm ${this.name}`;
  },
};

console.log(user.greet()); // "Hi, I'm Sara": called as a method, this = user

const detached = user.greet;
// console.log(detached()); // this is no longer user (undefined in strict mode, so it throws or gives "undefined")

// Three ways to fix it:
const bound = user.greet.bind(user);       // returns a new function with this fixed
console.log(bound());                      // "Hi, I'm Sara"

function introduce(city, country) {
  return `${this.name} from ${city}, ${country}`;
}

console.log(introduce.call(user, "Lahore", "Pakistan"));    // arguments listed
console.log(introduce.apply(user, ["Lahore", "Pakistan"])); // arguments as an array
```

| Method | Calls the function now? | Arguments | Returns |
| --- | --- | --- | --- |
| `call(thisArg, a, b)` | Yes | Listed individually | The function's result |
| `apply(thisArg, [a, b])` | Yes | As an array | The function's result |
| `bind(thisArg, a)` | **No** | Can pre-fill some | A new function |

**Arrow functions and `this`**

```javascript
const timer = {
  seconds: 0,
  start() {
    // arrow function: this comes from start(), so this = timer
    setInterval(() => {
      this.seconds += 1;
    }, 1000);
  },
};
```

If you wrote `setInterval(function () { this.seconds += 1; }, 1000)`, `this` would not be `timer`.

**Rule of thumb for how `this` is set**

1. `new Foo()` → the new object
2. `foo.call/apply/bind(obj)` → `obj`
3. `obj.foo()` → `obj`
4. Plain `foo()` → `undefined` in strict mode and modules (or the global object in sloppy mode)
5. Arrow function → inherited from the surrounding code

**Common mistakes**

- Passing `obj.method` as a callback without binding.
- Using an arrow function as an object method and expecting `this` to be the object.

---

### 5.4 Prototypes, Classes, and Encapsulation

**What it is.** Every JavaScript object has a hidden link to another object called its *prototype*. If a property is not found on the object, JavaScript looks at its prototype, then that object's prototype, and so on. That chain is how inheritance works.

`class` syntax is cleaner syntax built on top of this system. It does not replace it.

```javascript
// Prototype-based (what class does under the hood)
function Animal(name) {
  this.name = name;
}
Animal.prototype.speak = function () {
  return `${this.name} makes a sound`;
};

function Dog(name) {
  Animal.call(this, name); // reuse the parent constructor
}
Dog.prototype = Object.create(Animal.prototype);
Dog.prototype.constructor = Dog;
Dog.prototype.speak = function () {
  return `${this.name} barks`;
};

console.log(new Dog("Rex").speak()); // "Rex barks"
```

```javascript
// Modern class syntax, with real private fields
class BankAccount {
  #balance = 0; // truly private: not accessible outside the class

  constructor(owner, initial = 0) {
    this.owner = owner;
    this.#balance = initial;
  }

  deposit(amount) {
    if (amount <= 0) throw new Error("Deposit must be positive");
    this.#balance += amount;
    return this;           // allows chaining
  }

  withdraw(amount) {
    if (amount > this.#balance) throw new Error("Insufficient funds");
    this.#balance -= amount;
    return this;
  }

  get balance() {
    return this.#balance;
  }
}

class SavingsAccount extends BankAccount {
  constructor(owner, initial, rate) {
    super(owner, initial);
    this.rate = rate;
  }
  addInterest() {
    return this.deposit(this.balance * this.rate);
  }
}

const acc = new SavingsAccount("Ali", 1000, 0.05);
acc.addInterest().withdraw(50);
console.log(acc.balance); // 1000 + 50 - 50 = 1000
// console.log(acc.#balance); // SyntaxError: private field
```

**Explanation.** `#balance` can only be read inside the class body. `extends` sets up the prototype chain, and `super` calls the parent constructor. The getter `balance` gives read-only access from outside.

```mermaid
flowchart LR
    inst["acc instance"] --> sp["SavingsAccount.prototype<br/>addInterest"]
    sp --> bp["BankAccount.prototype<br/>deposit, withdraw, balance"]
    bp --> op["Object.prototype"]
    op --> nul["null"]
```

**Real-world use.** Class-based code is common in Node.js libraries, and you will see it in React class components (older code) and many SDKs. Even if you prefer functions, you need to read it.

**Common mistakes**

- Forgetting to call `super()` before using `this` in a subclass constructor.
- Thinking `class` makes JavaScript "classical." It is still prototype-based.
- Using `new` incorrectly or forgetting it on constructor functions.
- Deep inheritance hierarchies. Prefer composition when in doubt.

---

### 5.5 Callbacks, Promises, and Async/Await

**What it is.** JavaScript is single-threaded, so slow operations (network, timers, file I/O) must be asynchronous. There are three generations of handling that:

| Style | Looks like | Problem it solves or creates |
| --- | --- | --- |
| Callbacks | `doThing(data, (err, result) => ...)` | Works, but nesting gets ugly (callback hell) |
| Promises | `doThing().then(...).catch(...)` | Flat chains, standardised error handling |
| Async/await | `const result = await doThing()` | Reads like synchronous code, built on promises |

```javascript
// 1. Callback style
function loadUserCb(id, callback) {
  setTimeout(() => {
    if (id <= 0) return callback(new Error("Invalid id"));
    callback(null, { id, name: "User " + id });
  }, 300);
}

loadUserCb(1, (err, user) => {
  if (err) return console.error(err.message);
  console.log(user);
});

// 2. Promise style
function loadUser(id) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (id <= 0) return reject(new Error("Invalid id"));
      resolve({ id, name: "User " + id });
    }, 300);
  });
}

loadUser(1)
  .then((user) => console.log(user))
  .catch((err) => console.error(err.message))
  .finally(() => console.log("done"));

// 3. async/await
async function main() {
  try {
    const user = await loadUser(1);
    console.log(user);
    await loadUser(-1); // throws
  } catch (err) {
    console.error("Caught:", err.message);
  } finally {
    console.log("cleanup");
  }
}
main();
```

**Running promises in parallel**

```javascript
async function loadMany() {
  // Sequential: about 900ms
  // const a = await loadUser(1);
  // const b = await loadUser(2);
  // const c = await loadUser(3);

  // Parallel: about 300ms
  const [a, b, c] = await Promise.all([loadUser(1), loadUser(2), loadUser(3)]);
  console.log(a, b, c);

  // When some may fail and you still want every result:
  const results = await Promise.allSettled([loadUser(1), loadUser(-1)]);
  results.forEach((r) =>
    console.log(r.status, r.status === "fulfilled" ? r.value : r.reason.message)
  );
}
loadMany();
```

| Combinator | Resolves when | Rejects when |
| --- | --- | --- |
| `Promise.all` | All succeed | **Any** fails |
| `Promise.allSettled` | All finish (success or failure) | Never |
| `Promise.race` | First settles | First rejects |
| `Promise.any` | First succeeds | All fail |

**Real-world use.** Loading a dashboard that needs user data, notifications, and settings at the same time. Without `Promise.all`, you wait for each in sequence for no reason.

**Common mistakes**

- Forgetting `await`, then wondering why you got `Promise { <pending> }`.
- `await` inside `forEach`. It does not wait. Use `for...of` or `Promise.all(array.map(...))`.
- Sequential `await`s for independent work.
- No error handling. An unhandled rejection can crash a Node.js process.
- Writing `new Promise` around something that already returns a promise.

---

### 5.6 Fetch API and HTTP Basics

**What HTTP is.** The browser sends a **request** (method, URL, headers, optional body). The server sends back a **response** (status code, headers, body).

| Method | Typical use |
| --- | --- |
| `GET` | Read data |
| `POST` | Create data |
| `PUT` / `PATCH` | Replace / partially update data |
| `DELETE` | Remove data |

| Status range | Meaning | Examples |
| --- | --- | --- |
| `2xx` | Success | `200 OK`, `201 Created`, `204 No Content` |
| `3xx` | Redirect | `301`, `304 Not Modified` |
| `4xx` | Client error | `400`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found`, `429 Too Many Requests` |
| `5xx` | Server error | `500`, `502`, `503` |

**The most important fetch fact**

> `fetch()` only rejects on **network failure**. A `404` or `500` response is still a "successful" fetch. You must check `response.ok` yourself.

This catches almost everyone once.

```javascript
// A reusable request helper
async function request(url, options = {}) {
  const response = await fetch(url, {
    headers: { "Content-Type": "application/json", ...options.headers },
    ...options,
  });

  if (!response.ok) {
    // Try to include whatever the server said
    const text = await response.text().catch(() => "");
    throw new Error(`HTTP ${response.status} ${response.statusText} ${text}`.trim());
  }

  // 204 has no body
  return response.status === 204 ? null : response.json();
}

// GET
const post = await request("https://jsonplaceholder.typicode.com/posts/1");
console.log(post.title);

// POST
const created = await request("https://jsonplaceholder.typicode.com/posts", {
  method: "POST",
  body: JSON.stringify({ title: "Hello", body: "World", userId: 1 }),
});
console.log(created);
```

> Top-level `await` works in ES modules (`.mjs`, or `"type": "module"` in `package.json`, or `<script type="module">`). Node.js 18+ and all modern browsers have `fetch`.

**Cancelling a request with `AbortController`**

```javascript
const controller = new AbortController();

fetch("https://jsonplaceholder.typicode.com/posts", { signal: controller.signal })
  .then((r) => r.json())
  .then((data) => console.log(data.length))
  .catch((err) => {
    if (err.name === "AbortError") console.log("Request cancelled");
    else console.error(err);
  });

controller.abort(); // cancels it
```

**Real-world use.** In a search box, cancel the previous request when the user types again, so a slow earlier response cannot overwrite a newer result. That is a real bug in real apps.

**Common mistakes**

- Not checking `response.ok`.
- Forgetting `JSON.stringify` on the body, or the `Content-Type` header.
- Calling `.json()` twice. The body can only be read once.
- Ignoring loading and error states in the UI.
- Putting secrets (API keys) in frontend code. Anything in the browser is public.

---

## 6. JavaScript Design Patterns

**What they are.** Design patterns are named, repeatable solutions to problems that keep coming up. They are not libraries or syntax.

**Why learn them.** They give you a vocabulary ("let's use an observer here") and help you organize code that would otherwise turn into one 800-line file. You will meet these ideas again in React state, Redux, Node.js `EventEmitter`, and every plugin system.

> Do not force patterns into everything. A pattern is useful when it removes a real problem. If a plain function does the job, use the plain function.

### 6.1 Module Pattern and IIFE

**IIFE** stands for Immediately Invoked Function Expression. It is a function that runs as soon as it is defined, creating a private scope.

```javascript
const CartModule = (function () {
  // private
  const items = [];

  function findIndex(id) {
    return items.findIndex((item) => item.id === id);
  }

  // public API
  return {
    add(item) {
      const i = findIndex(item.id);
      if (i === -1) items.push({ ...item, qty: 1 });
      else items[i].qty += 1;
    },
    remove(id) {
      const i = findIndex(id);
      if (i !== -1) items.splice(i, 1);
    },
    total() {
      return items.reduce((sum, item) => sum + item.price * item.qty, 0);
    },
    count() {
      return items.length;
    },
  };
})();

CartModule.add({ id: 1, name: "Book", price: 20 });
CartModule.add({ id: 1, name: "Book", price: 20 });
CartModule.add({ id: 2, name: "Pen", price: 5 });
console.log(CartModule.total()); // 45
console.log(CartModule.items);   // undefined: it is private
```

**Explanation.** The IIFE runs once and returns an object. `items` and `findIndex` live inside the closure, so outside code can only use what was returned.

**Real-world use.** Before ES modules existed, this was how people avoided polluting the global scope. You will still see it in older code and libraries.

**Today:** use ES modules (`import` / `export`). Each file is already its own scope. The module pattern is still worth knowing because it shows closures doing real work.

```javascript
// cart.js (ES module)
const items = [];
export function add(item) { items.push(item); }
export function count() { return items.length; }

// main.js
import { add, count } from "./cart.js";
```

### 6.2 Revealing Module Pattern

Same idea, but you write everything privately first and then "reveal" what you want public. It keeps the public API in one place.

```javascript
const Logger = (function () {
  const logs = [];

  function format(level, msg) {
    return `[${new Date().toISOString()}] ${level.toUpperCase()}: ${msg}`;
  }
  function info(msg)  { logs.push(format("info", msg)); }
  function error(msg) { logs.push(format("error", msg)); }
  function dump()     { return [...logs]; } // return a copy, not the original

  return { info, error, dump }; // the reveal
})();

Logger.info("App started");
Logger.error("Something failed");
console.log(Logger.dump());
```

**Why it is nice:** the returned object at the bottom reads like a table of contents. **Trade-off:** if a public function calls another public function internally, replacing one later via the returned object will not change what the other one calls.

### 6.3 Factory Functions

**What it is.** A function that returns a new object. No `new`, no `this`, no classes.

**Why use it.** Simple object creation, private state through closures, and flexible composition.

```javascript
function createUser(name, role = "viewer") {
  let loginCount = 0; // private

  return {
    name,
    role,
    login() {
      loginCount += 1;
      return `${name} logged in (${loginCount} times)`;
    },
    can(action) {
      const permissions = {
        admin: ["read", "write", "delete"],
        editor: ["read", "write"],
        viewer: ["read"],
      };
      return (permissions[role] ?? []).includes(action);
    },
  };
}

const admin = createUser("Ayesha", "admin");
const guest = createUser("Zain");

console.log(admin.can("delete")); // true
console.log(guest.can("write"));  // false
console.log(guest.login());       // "Zain logged in (1 times)"
```

**Composition instead of inheritance**

```javascript
const canSerialize = (state) => ({
  toJSON: () => JSON.stringify(state),
});

const canLog = (state) => ({
  log: () => console.log(`[${state.name}]`),
});

function createProduct(name, price) {
  const state = { name, price };
  return { ...state, ...canSerialize(state), ...canLog(state) };
}

const p = createProduct("Laptop", 900);
p.log();
console.log(p.toJSON());
```

| | Class | Factory function |
| --- | --- | --- |
| Needs `new` | Yes | No |
| `this` issues | Possible | None |
| Private state | `#private` fields | Closures |
| Memory | Methods shared via prototype | Each object gets its own copies of methods |
| `instanceof` | Works | Does not |

Neither is "better." Know both.

### 6.4 Observer Pattern

**What it is.** One object (the *subject*, or event emitter) keeps a list of subscribers and notifies them when something happens. The subscribers do not need to know about each other.

**Why use it.** It decouples the thing that triggers an event from everything that reacts to it. Adding a new reaction does not require changing the source.

```mermaid
sequenceDiagram
    participant Cart as Cart (subject)
    participant UI as UI listener
    participant Log as Analytics listener
    participant Mail as Email listener
    UI->>Cart: subscribe("itemAdded", fn)
    Log->>Cart: subscribe("itemAdded", fn)
    Mail->>Cart: subscribe("checkout", fn)
    Note over Cart: Something happens
    Cart->>UI: publish itemAdded
    Cart->>Log: publish itemAdded
```

```javascript
class EventEmitter {
  #listeners = new Map(); // eventName -> Set of callbacks

  on(event, callback) {
    if (!this.#listeners.has(event)) this.#listeners.set(event, new Set());
    this.#listeners.get(event).add(callback);
    return () => this.off(event, callback); // returns an unsubscribe function
  }

  off(event, callback) {
    this.#listeners.get(event)?.delete(callback);
  }

  once(event, callback) {
    const wrapper = (...args) => {
      this.off(event, wrapper);
      callback(...args);
    };
    return this.on(event, wrapper);
  }

  emit(event, ...args) {
    // copy so listeners can unsubscribe during emit without breaking the loop
    [...(this.#listeners.get(event) ?? [])].forEach((cb) => {
      try {
        cb(...args);
      } catch (err) {
        console.error(`Listener for "${event}" threw:`, err);
      }
    });
  }
}

// Usage
const store = new EventEmitter();

const stopUi = store.on("itemAdded", (item) => console.log("UI: show", item.name));
store.on("itemAdded", (item) => console.log("Analytics: track", item.name));
store.once("checkout", () => console.log("Email: send receipt (only once)"));

store.emit("itemAdded", { name: "Book" });
stopUi(); // unsubscribe the UI listener
store.emit("itemAdded", { name: "Pen" }); // UI no longer reacts
store.emit("checkout");
store.emit("checkout"); // nothing: once() already ran
```

**Real-world use.** Node.js `EventEmitter`, DOM `addEventListener`, state management libraries, WebSocket message handling, notification systems.

**Common mistakes**

- Never unsubscribing. Listeners pile up and leak memory.
- One listener throwing and stopping the others (the `try/catch` above prevents this).
- Modifying the listener list while iterating over it.

---

## 7. JavaScript Performance Optimization

**The honest rule:** measure first. Open DevTools (Performance and Network tabs), find the real bottleneck, then optimize. Optimizing the wrong thing is just writing more complex code for no benefit.

### 7.1 Debouncing and Throttling

Some events fire absurdly often: `input`, `scroll`, `resize`, `mousemove`. Running expensive code on each one wastes CPU, network, and battery.

| | Debounce | Throttle |
| --- | --- | --- |
| Idea | Wait until the user **stops**, then run once | Run at most **once per interval**, no matter how often it fires |
| Analogy | Elevator door: keeps waiting while people keep stepping in | Water tap with a limiter: one drop per second |
| Good for | Search-as-you-type, form validation, autosave | Scroll position, resize, drag, button spam |

```javascript
function debounce(fn, delay = 300) {
  let timerId;
  return function (...args) {
    clearTimeout(timerId);
    timerId = setTimeout(() => fn.apply(this, args), delay);
  };
}

function throttle(fn, interval = 300) {
  let lastRun = 0;
  return function (...args) {
    const now = Date.now();
    if (now - lastRun >= interval) {
      lastRun = now;
      fn.apply(this, args);
    }
  };
}
```

```html
<input id="search" placeholder="Type to search..." />
<script>
  const input = document.getElementById("search");

  const runSearch = debounce((event) => {
    console.log("Searching for:", event.target.value);
  }, 400);

  input.addEventListener("input", runSearch);

  window.addEventListener(
    "scroll",
    throttle(() => console.log("scroll position:", window.scrollY), 200)
  );
</script>
```

**Explanation.** `debounce` returns a new function that holds `timerId` in a closure. Each call cancels the previous timer and starts a new one. Only the final call after a quiet period actually runs. `throttle` remembers when it last ran and ignores calls that come too soon.

**Real-world use.** A search box hitting an API on every keystroke will send "r", "re", "rea", "reac", "react" as five requests. Debounced, it sends one.

**Common mistakes**

- Creating a new debounced function on every render or every event, so the timer is never shared. Create it **once**.
- Forgetting `this` and arguments forwarding.
- Using a debounce where you really need throttle (a scroll tracker that only updates after scrolling stops).
- Not handling out-of-order responses. Combine with `AbortController` (see 5.6).

**Extension:** add a `cancel()` method to `debounce` and a trailing call to `throttle`.

### 7.2 Lazy Loading and Intersection Observer

**What it is.** Do not load things until the user is about to see them. `IntersectionObserver` tells you when an element enters (or leaves) the viewport, without scroll listeners.

```html
<img data-src="https://picsum.photos/600/400?random=1" alt="Sample 1" width="600" height="400" />
<img data-src="https://picsum.photos/600/400?random=2" alt="Sample 2" width="600" height="400" />
<!-- more images below the fold -->

<script>
  const observer = new IntersectionObserver(
    (entries, obs) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        const img = entry.target;
        img.src = img.dataset.src;     // start loading now
        img.removeAttribute("data-src");
        obs.unobserve(img);            // stop watching: job done
      });
    },
    { rootMargin: "200px 0px", threshold: 0 } // start 200px before it appears
  );

  document.querySelectorAll("img[data-src]").forEach((img) => observer.observe(img));
</script>
```

**Explanation.** The real URL sits in `data-src`, so the browser does not fetch it. When an image gets within 200px of the viewport, we copy it into `src` and stop observing it.

**Good to know:** modern browsers support `<img loading="lazy">` natively, which is the simplest option for plain images. Use `IntersectionObserver` for custom behavior: infinite scroll, "fade in on scroll," analytics for "did the user see this section," or lazy loading things that are not images.

**Common mistakes**

- Forgetting `width` and `height`, causing layout shift when images load.
- Not calling `unobserve` after loading.
- Lazy loading the hero image at the top of the page, which makes things slower.

### 7.3 Code Splitting with Dynamic Import

**What it is.** `import()` loads a module on demand and returns a promise. Bundlers like Vite and webpack turn it into a separate chunk.

```javascript
// main.js
const button = document.getElementById("export-btn");

button.addEventListener("click", async () => {
  button.disabled = true;
  button.textContent = "Loading...";

  try {
    const { exportReport } = await import("./exportReport.js"); // loaded only now
    exportReport();
  } catch (err) {
    console.error("Failed to load module:", err);
  } finally {
    button.disabled = false;
    button.textContent = "Export";
  }
});
```

```javascript
// exportReport.js
export function exportReport() {
  console.log("Exporting heavy report...");
}
```

**Why use it.** Most users never click "Export." Why make every visitor download the code for it? You will use this idea constantly in React (`React.lazy`) and Next.js (`dynamic`).

**Common mistakes:** not handling a failed load (offline, deploy changed filenames), and splitting tiny modules where the extra request costs more than it saves.

### 7.4 Reflows, Repaints, and DocumentFragment

**The idea.** When you change the DOM, the browser may need to recalculate layout (*reflow*) and redraw pixels (*repaint*). Doing this hundreds of times in a loop is slow.

```javascript
const list = document.getElementById("list");
const data = Array.from({ length: 1000 }, (_, i) => `Item ${i + 1}`);

// Slow: touches the live DOM 1000 times
data.forEach((text) => {
  const li = document.createElement("li");
  li.textContent = text;
  list.appendChild(li);
});

// Better: build off-screen, insert once
const fragment = document.createDocumentFragment();
data.forEach((text) => {
  const li = document.createElement("li");
  li.textContent = text;
  fragment.appendChild(li);
});
list.appendChild(fragment); // one insertion, one layout
```

**Layout thrashing: a related mistake**

```javascript
// Bad: alternating reads and writes forces layout every iteration
items.forEach((el) => {
  const h = el.offsetHeight;          // read forces layout
  el.style.height = h + 10 + "px";    // write invalidates layout
});

// Better: batch reads, then batch writes
const heights = items.map((el) => el.offsetHeight);
items.forEach((el, i) => { el.style.height = heights[i] + 10 + "px"; });
```

**Other quick wins:** toggle CSS classes instead of setting many inline styles; use `transform` and `opacity` for animations; use event delegation (one listener on the parent) instead of one per child.

```javascript
// Event delegation: one listener handles every <li>, even ones added later
list.addEventListener("click", (event) => {
  const li = event.target.closest("li");
  if (li && list.contains(li)) console.log("Clicked:", li.textContent);
});
```

> Honest note: for 1000 items the difference may be small on a fast laptop. It becomes real with large lists or slow phones, and the habit is worth building. Frameworks like React do this kind of batching for you, which is why understanding the underlying cost helps.

### 7.5 Memory Leaks: Timers and Event Listeners

**What it is.** JavaScript has garbage collection, but it can only free things that nothing references anymore. Timers, listeners, and closures often keep references alive without you noticing.

```javascript
// Leaky: interval keeps running forever and keeps `heavyData` alive
function startPolling() {
  const heavyData = new Array(1_000_000).fill("x");
  setInterval(() => {
    console.log(heavyData.length);
  }, 1000);
}

// Clean: keep the id and clear it
function startPollingSafely() {
  const heavyData = new Array(1_000_000).fill("x");
  const id = setInterval(() => console.log(heavyData.length), 1000);
  return () => clearInterval(id); // caller can stop it
}

const stop = startPollingSafely();
setTimeout(stop, 5000);
```

```javascript
// Event listeners: remove them when the thing they belong to goes away
function mountWidget(container) {
  const controller = new AbortController();

  window.addEventListener("resize", onResize, { signal: controller.signal });
  document.addEventListener("keydown", onKey, { signal: controller.signal });

  function onResize() { /* ... */ }
  function onKey(e) { /* ... */ }

  return function unmount() {
    controller.abort();   // removes all listeners registered with this signal
    container.innerHTML = "";
  };
}
```

**Real-world use.** Single-page apps. If a component adds a `resize` listener and never removes it, every time the user navigates there, another copy gets added. This is exactly why React's `useEffect` has a cleanup function.

**How to check for leaks:** Chrome DevTools, Memory tab, take heap snapshots before and after repeating an action, and look for counts that keep growing.

---

## 8. Architecture and Code Organization

### 8.1 Separation of Concerns

**What it is.** Each part of your code should have **one job**. A very common split:

| Layer | Responsibility | Should NOT |
| --- | --- | --- |
| **API / data layer** | Talk to the server, `localStorage` | Touch the DOM |
| **Logic / state layer** | Business rules, validation, state changes | Touch the DOM or call `fetch` directly |
| **UI / DOM layer** | Render, listen to events | Contain business rules |

```mermaid
flowchart TB
    User(("User")) --> UI["UI layer<br/>render and DOM events"]
    UI --> Logic["Logic and state layer<br/>rules, validation, state"]
    Logic --> API["API and storage layer<br/>fetch, localStorage"]
    API --> Server[("Server or storage")]
    Logic -. "notifies" .-> UI
```

**Without separation (everything tangled)**

```javascript
button.addEventListener("click", async () => {
  const res = await fetch("/api/todos");
  const todos = await res.json();
  list.innerHTML = "";
  todos.filter((t) => !t.done).forEach((t) => {
    list.innerHTML += `<li>${t.title}</li>`;
  });
});
```

**With separation**

```javascript
// api.js: data only
export async function fetchTodos() {
  const res = await fetch("/api/todos");
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return res.json();
}

// todoLogic.js: pure functions, easy to test
export const getPending = (todos) => todos.filter((t) => !t.done);

// ui.js: DOM only
export function renderTodos(listEl, todos) {
  const fragment = document.createDocumentFragment();
  todos.forEach((t) => {
    const li = document.createElement("li");
    li.textContent = t.title; // textContent avoids injecting HTML
    fragment.appendChild(li);
  });
  listEl.replaceChildren(fragment);
}

// main.js: wires everything together
import { fetchTodos } from "./api.js";
import { getPending } from "./todoLogic.js";
import { renderTodos } from "./ui.js";

document.getElementById("load").addEventListener("click", async () => {
  try {
    const todos = await fetchTodos();
    renderTodos(document.getElementById("list"), getPending(todos));
  } catch (err) {
    console.error(err);
  }
});
```

**Why it matters:** you can change the API without touching the UI, test the logic without a browser, and replace plain DOM code with React later without rewriting everything. This is the same separation React will push you toward.

**Security note:** `innerHTML` with data from users or APIs is an XSS risk. Prefer `textContent` or `createElement`.

### 8.2 Custom Utilities: map, filter, reduce

Rebuilding built-ins is one of the best ways to understand callbacks, higher-order functions, and `this`.

```javascript
function myMap(array, callback, thisArg) {
  const result = [];
  for (let i = 0; i < array.length; i++) {
    if (i in array) result[i] = callback.call(thisArg, array[i], i, array);
  }
  return result;
}

function myFilter(array, callback, thisArg) {
  const result = [];
  for (let i = 0; i < array.length; i++) {
    if (i in array && callback.call(thisArg, array[i], i, array)) {
      result.push(array[i]);
    }
  }
  return result;
}

function myReduce(array, callback, initialValue) {
  let index = 0;
  let accumulator;

  if (arguments.length >= 3) {
    accumulator = initialValue;
  } else {
    if (array.length === 0) {
      throw new TypeError("Reduce of empty array with no initial value");
    }
    accumulator = array[0];
    index = 1;
  }

  for (; index < array.length; index++) {
    if (index in array) accumulator = callback(accumulator, array[index], index, array);
  }
  return accumulator;
}

const nums = [1, 2, 3, 4, 5];
console.log(myMap(nums, (n) => n * 2));                 // [2, 4, 6, 8, 10]
console.log(myFilter(nums, (n) => n % 2 === 0));        // [2, 4]
console.log(myReduce(nums, (sum, n) => sum + n, 0));    // 15
console.log(myReduce(nums, (a, b) => Math.max(a, b)));  // 5
```

**Explanation.** All three are *higher-order functions*: they accept a function as an argument. The `i in array` check skips holes in sparse arrays, like the built-ins do. `reduce` has to handle "no initial value," which is the part people usually forget.

**Common mistakes**

- Mutating the original array inside `map`.
- Using `map` when you do not use the returned array (use `forEach` or a loop).
- Calling `reduce` on an empty array without an initial value.
- In interviews, attaching to `Array.prototype` is fine as an exercise. In real code, do not modify built-in prototypes.

**Bonus: compose and memoize**

```javascript
const compose = (...fns) => (x) => fns.reduceRight((acc, fn) => fn(acc), x);
const addOne = (n) => n + 1;
const double = (n) => n * 2;
console.log(compose(double, addOne)(5)); // double(addOne(5)) = 12

function memoize(fn) {
  const cache = new Map();
  return (...args) => {
    const key = JSON.stringify(args);
    if (cache.has(key)) return cache.get(key);
    const value = fn(...args);
    cache.set(key, value);
    return value;
  };
}
const slowSquare = memoize((n) => { console.log("computing"); return n * n; });
slowSquare(4); // computing
slowSquare(4); // cached
```

### 8.3 Shallow Clone vs Deep Clone

**The problem.** Objects and arrays are copied by **reference**.

```javascript
const original = { name: "Hira", address: { city: "Lahore" }, tags: ["a", "b"] };

const alias = original;           // not a copy at all
const shallow = { ...original };  // copies top-level only (also Object.assign, Array.from, slice)

shallow.name = "Changed";
shallow.address.city = "Karachi"; // address is shared!

console.log(original.name);         // "Hira"    (top-level was copied)
console.log(original.address.city); // "Karachi" (nested object was NOT copied)
```

**Deep cloning options**

```javascript
// 1. structuredClone: built into modern browsers and Node.js 17+
const deep1 = structuredClone(original);

// 2. JSON trick: quick, but lossy
const deep2 = JSON.parse(JSON.stringify(original));
// Loses: undefined, functions, Symbols, Map/Set contents, NaN becomes null,
// Dates become strings, and it throws on circular references.

// 3. Manual recursive version
function deepClone(value, seen = new WeakMap()) {
  if (value === null || typeof value !== "object") return value; // primitives and functions
  if (value instanceof Date) return new Date(value);
  if (seen.has(value)) return seen.get(value);                   // circular reference

  if (value instanceof Map) {
    const m = new Map();
    seen.set(value, m);
    value.forEach((v, k) => m.set(deepClone(k, seen), deepClone(v, seen)));
    return m;
  }
  if (value instanceof Set) {
    const s = new Set();
    seen.set(value, s);
    value.forEach((v) => s.add(deepClone(v, seen)));
    return s;
  }

  const copy = Array.isArray(value) ? [] : Object.create(Object.getPrototypeOf(value));
  seen.set(value, copy);
  for (const key of Reflect.ownKeys(value)) {
    copy[key] = deepClone(value[key], seen);
  }
  return copy;
}

const a = { name: "loop", when: new Date() };
a.self = a; // circular
const b = deepClone(a);
console.log(b.self === b); // true: structure preserved, no infinite loop
```

**Explanation.** The `WeakMap` remembers objects already cloned, which is how we survive circular references. `structuredClone` already handles those cases for you, but it cannot clone functions, so do not be surprised when it throws on them.

**Real-world use.** Copying state before modifying it (React expects you to **not** mutate state), saving snapshots for undo/redo, and passing data to workers.

**Common mistake:** deep cloning everything "just in case." It costs memory and time. Clone only what you change, or use immutable update patterns like `{ ...state, user: { ...state.user, name } }`.

---

## 9. Browser Internals: Call Stack, Web APIs, and the Event Loop

**The core fact.** JavaScript runs one thing at a time. The browser (or Node.js) provides extra machinery so that slow things do not freeze everything.

```mermaid
flowchart LR
    subgraph Engine["JavaScript engine"]
        CS["Call Stack"]
        HEAP["Heap"]
    end
    subgraph Host["Browser or Node.js"]
        WA["Web APIs<br/>timers, DOM events, fetch"]
    end
    MQ["Microtask queue<br/>promise callbacks"]
    TQ["Task queue<br/>timer and event callbacks"]
    EL(("Event Loop"))

    CS -->|"async work handed off"| WA
    WA -->|"timer done / response arrived"| TQ
    WA -->|"promise settled"| MQ
    EL -->|"stack empty? run all microtasks first"| MQ
    EL -->|"then take one task"| TQ
    MQ --> CS
    TQ --> CS
```

### 9.1 Call Stack

The call stack tracks "where we are." Calling a function pushes a frame, returning pops it.

```javascript
function third()  { console.log("third");  }
function second() { third();  console.log("second"); }
function first()  { second(); console.log("first");  }
first();
// Output: third, second, first
```

Stack during `third()`: `third` → `second` → `first` → global. Infinite recursion fills it up:

```javascript
function boom() { boom(); }
// boom(); // RangeError: Maximum call stack size exceeded
```

**Blocking the stack.** A long synchronous loop freezes the page because nothing else can run:

```javascript
// Do NOT run this on a page you care about
// while (true) {}
```

Fix: split work into chunks with `setTimeout`/`requestAnimationFrame`, or move it to a Web Worker.

### 9.2 Web APIs and the Event Loop

`setTimeout`, `fetch`, DOM events, and `IntersectionObserver` are **not** part of the JavaScript language. They are provided by the browser (or Node.js). When you call `setTimeout`, JavaScript hands the timer to the host, and the stack moves on. When the timer finishes, the callback is placed in a queue. The **event loop** only moves a callback onto the stack when the stack is **empty**.

```javascript
console.log("1: start");

setTimeout(() => console.log("3: timeout, 0ms"), 0);

console.log("2: end");
// Output: 1, 2, 3
```

Even with `0` ms, the callback waits until the current synchronous code is done. `setTimeout(fn, 0)` means "as soon as possible after the stack clears," not "right now."

**Synchronous vs asynchronous**

| | Synchronous | Asynchronous |
| --- | --- | --- |
| Execution | One line after another, each waits for the previous | Starts now, finishes later; the rest of the code continues |
| Examples | Loops, math, `JSON.parse` | `setTimeout`, `fetch`, events, promises |
| Blocks the page? | Yes, if slow | No |

### 9.3 Microtasks vs Macrotasks

There are **two** queues, and they have different priority:

- **Macrotasks (the "task queue"):** `setTimeout`, `setInterval`, DOM events, I/O.
- **Microtasks:** promise callbacks (`.then`, `.catch`, `await` continuations) and `queueMicrotask`.

After each macrotask, the event loop runs **all** microtasks until that queue is empty, before it takes the next macrotask.

```javascript
console.log("A: sync");

setTimeout(() => console.log("E: macrotask (setTimeout)"), 0);

Promise.resolve().then(() => console.log("C: microtask (promise)"));

queueMicrotask(() => console.log("D: microtask (queueMicrotask)"));

console.log("B: sync");

// Output:
// A: sync
// B: sync
// C: microtask (promise)
// D: microtask (queueMicrotask)
// E: macrotask (setTimeout)
```

**Predict this one before running it**

```javascript
async function foo() {
  console.log("foo start");
  await null;                       // everything after await is a microtask
  console.log("foo after await");
}

console.log("script start");
setTimeout(() => console.log("timeout"), 0);
foo();
Promise.resolve().then(() => console.log("promise"));
console.log("script end");

// script start
// foo start
// script end
// foo after await
// promise
// timeout
```

**Why:** `foo()` runs synchronously until the first `await`. The rest of `foo` is queued as a microtask *before* the `.then` callback is queued, so it runs first. The timeout is a macrotask and waits for all microtasks.

**Common mistakes**

- Assuming `setTimeout(fn, 0)` runs immediately.
- Starving the event loop by queueing microtasks forever (a promise that keeps scheduling another promise never lets rendering or timers run).
- Thinking `async/await` makes code run in parallel. It does not. It is syntax over promises, still on one thread.

---

## 10. Practical Coding Exercises

Do these **without copying** the examples above. Open a blank file and write them from memory. When you get stuck, that is the exact part you need to study.

### Closures and scope

1. Write `once(fn)` so the wrapped function runs only the first time and returns the first result on every later call.
2. Write `createRateLimiter(limit)` that returns a function allowing at most `limit` calls, then returns `"limit reached"`.
3. Fix the broken `var` loop in 5.2 in three different ways (`let`, an IIFE, `forEach`).

### `this`, `call`, `apply`, `bind`

4. Write your own `Function.prototype.myBind` that supports pre-filled arguments.
5. Borrow `Array.prototype.slice` with `call` to convert `arguments` into a real array.

### OOP and patterns

6. Build a `Shape` base class and `Circle`/`Rectangle` subclasses with an `area()` method and a `toString()`.
7. Rebuild the same thing as factory functions with composition.
8. Add `once` and `off` to your own EventEmitter. Make sure `off` inside a listener does not break `emit`.
9. Build a `Store` with `getState`, `setState`, and `subscribe`. Notify subscribers only when state actually changes.

### Async and fetch

10. Write `sleep(ms)` using promises, then `retry(fn, times, delayMs)` using it.
11. Write `fetchWithTimeout(url, ms)` using `AbortController`.
12. Write `promiseAll` from scratch (without using `Promise.all`).
13. Fetch users and posts in parallel and show the loading, success, and error states in the console.

### Performance

14. Add `cancel()` and `flush()` to your `debounce`.
15. Write `throttle` with both leading and trailing calls.
16. Lazy load 50 images using `IntersectionObserver`, then compare network requests with and without it in DevTools.

### Utilities

17. Implement `myMap`, `myFilter`, `myReduce`, `myFlat` (with depth), and `myFind` from scratch.
18. Write `deepEqual(a, b)` for nested objects and arrays.
19. Write `pipe(...fns)` and `curry(fn)`.

### Event loop

20. Without running it, predict the output of five snippets mixing `setTimeout`, promises, `async/await`, and `queueMicrotask`. Then run them and check.

---

## 11. Hands-On JavaScript Projects

This is the important part. Watching the video is the easy part. Building these is how it sticks.

**Rules**

- Use plain JavaScript, HTML, and CSS. No frameworks. That is the point of this module.
- Use **ES modules** (`<script type="module">`) from Project 3 onward.
- To run modules locally you need a server (the file:// protocol blocks them). Use `npx serve`, `python -m http.server`, or VS Code Live Server.
- Commit often. Write a short README for every project: what it does, how to run it, what you learned.
- Do not ask an AI tool to write the whole project. Use it to explain an error after you have tried, and that is it.

```mermaid
flowchart LR
    P1["Project 1<br/>Debounced Search"] --> P2["Project 2<br/>Event System"]
    P2 --> P3["Project 3<br/>Modular Task Manager"]
    P3 --> P4["Project 4<br/>API Dashboard"]
    P4 --> P5["Project 5<br/>Optimized Gallery"]
    P5 --> PF["Final Project<br/>Production-Style App"]
```

For public APIs, JSONPlaceholder, DummyJSON, Open-Meteo, and the public GitHub REST API are good practice choices. Check their docs, because endpoints and limits can change. (The unauthenticated GitHub API has a low hourly rate limit, which is itself a useful thing to handle.)

---

### Project 1: Debounced Search

**Objective.** Build a search box that queries an API as the user types, without spamming it.

**Features**

- Search input with debounced requests (about 300 to 500 ms)
- Fetch results from a public API
- Loading indicator, empty state ("No results"), and error message with a retry button
- Results rendered as cards or a list
- Ignores outdated responses

**Concepts practiced:** debouncing, closures, Fetch API, async/await, `AbortController`, error handling, DOM rendering.

**Suggested structure**

```text
01-debounced-search/
├── index.html
├── style.css
└── src/
    ├── main.js        # wires input to search flow
    ├── api.js         # fetch logic
    ├── ui.js          # render, loading, error, empty states
    └── utils.js       # debounce
```

**Implementation requirements**

- Write `debounce` yourself.
- Cancel the previous in-flight request when a new one starts.
- Do not search for empty or whitespace-only input.
- Check `response.ok`.
- Never use `innerHTML` with API data.

**Expected outcome.** Typing "phone" quickly sends one request, not five. Slow networks never show stale results. Failures show a readable message.

**Extension challenges**

- Cache previous queries in a `Map`.
- Highlight matching text in results.
- Keyboard navigation (arrow keys and Enter).
- Store recent searches in `localStorage`.

---

### Project 2: JavaScript Event Management System

**Objective.** Build your own pub/sub system and prove it works with a visible demo.

**Features**

- `subscribe(event, handler)` returning an unsubscribe function
- `publish(event, payload)`
- `unsubscribe`, `once`, and support for multiple listeners per event
- A demo UI: a "notification center" where several widgets react to the same events

**Concepts practiced:** Observer pattern, closures, classes with private fields, `Map`/`Set`, error isolation.

**Suggested structure**

```text
02-event-system/
├── index.html
├── style.css
└── src/
    ├── EventBus.js
    ├── widgets/
    │   ├── notificationBadge.js
    │   ├── activityLog.js
    │   └── toastWidget.js
    └── main.js
```

**Implementation requirements**

- A listener that throws must not stop other listeners.
- Unsubscribing during a publish must not break iteration.
- Add a wildcard subscription (`"*"`) that receives all events.
- Write a few simple tests as plain `console.assert` checks or a small test page.

**Expected outcome.** Buttons publish events such as `user:login`, `cart:add`, and `error`. Three independent widgets react. You can toggle a widget off and it stops receiving events.

**Extension challenges**

- Event namespaces (`"cart:*"`).
- Listener priority ordering.
- Async publish that awaits all listeners.
- A max-listener warning (like Node.js) to detect leaks.

---

### Project 3: Modular Task Manager

**Objective.** Build a task manager where the code is organized like a real project.

**Features**

- Create, read, update, and delete tasks
- Mark complete, filter (all/active/done), and search
- Persist to `localStorage`
- Edit in place and delete with confirmation (a custom UI, not `confirm()`)
- Counts of remaining tasks

**Concepts practiced:** ES modules, separation of concerns, module pattern or factory functions, `localStorage`, event delegation, immutability.

**Suggested structure**

```text
03-task-manager/
├── index.html
├── style.css
└── src/
    ├── main.js            # app bootstrap and event wiring
    ├── storage.js         # load/save with try/catch and versioning
    ├── store.js           # state + actions + subscribe
    ├── taskLogic.js       # pure functions: add, toggle, filter, validate
    ├── ui/
    │   ├── render.js
    │   └── dom.js         # element lookups
    └── utils/
        └── id.js
```

**Implementation requirements**

- `taskLogic.js` has **no DOM and no storage** code.
- UI never mutates state directly. It calls store actions.
- Handle corrupted or missing `localStorage` data gracefully (`JSON.parse` can throw).
- Use one delegated click listener for the list.
- Use `crypto.randomUUID()` for ids.

**Expected outcome.** Refreshing the page keeps your tasks. You can replace `localStorage` with an API later by editing only `storage.js`.

**Extension challenges**

- Due dates and sorting.
- Drag-and-drop reordering.
- Undo/redo using state snapshots.
- Swap storage for a fake REST API (the interface should not change).

---

### Project 4: API-Based Dashboard

**Objective.** Pull data from multiple endpoints and present it as a dashboard that behaves well when things go wrong.

**Features**

- At least three data panels (for example weather, a list of posts or users, and a stats summary)
- Parallel loading with independent loading and error states per panel
- Manual refresh and optional auto-refresh
- Filters and sorting
- Clear error messages for network failure, `4xx`, and `5xx`

**Concepts practiced:** Fetch, async/await, `Promise.all`/`allSettled`, HTTP status handling, retries, dynamic rendering, error boundaries (by hand).

**Suggested structure**

```text
04-api-dashboard/
├── index.html
├── style.css
└── src/
    ├── main.js
    ├── services/
    │   ├── http.js        # request(), timeout, retry, error classes
    │   ├── weather.js
    │   └── users.js
    ├── state.js
    ├── components/
    │   ├── panel.js       # generic loading/error/success wrapper
    │   └── table.js
    └── utils/
        ├── format.js
        └── sleep.js
```

**Implementation requirements**

- A shared `request()` helper that checks `response.ok`, supports timeouts, and throws meaningful errors.
- One failing panel must **not** break the others (use `Promise.allSettled`).
- A retry with exponential backoff for `5xx` or network errors, but **not** for `4xx`.
- Cancel pending requests when refresh is pressed again.
- Clear any interval timers properly.

**Expected outcome.** You can disconnect from the internet and see each panel show an error and a retry button, while the layout remains intact.

**Extension challenges**

- Cache with a time-to-live.
- Show "last updated 2 minutes ago."
- Use dynamic `import()` to load a charting module only when a panel is expanded.
- Add a simple request log panel built on your EventBus from Project 2.

---

### Project 5: Performance-Optimized Image Gallery

**Objective.** Build a gallery that stays fast with hundreds of images, and prove it with measurements.

**Features**

- Grid of 200+ images (use a public image source or generated placeholders)
- Lazy loading with `IntersectionObserver`
- Batch rendering with `DocumentFragment`
- Infinite scroll or "Load more"
- Click to open a lightbox, close with Escape
- Category filter

**Concepts practiced:** Intersection Observer, DocumentFragment, event delegation, throttling, memory management, avoiding layout shift.

**Suggested structure**

```text
05-image-gallery/
├── index.html
├── style.css
└── src/
    ├── main.js
    ├── data.js            # generates or fetches image metadata
    ├── gallery.js         # build grid with DocumentFragment
    ├── lazyLoader.js      # IntersectionObserver logic
    ├── lightbox.js        # open/close, keyboard, cleanup
    └── utils.js           # throttle
```

**Implementation requirements**

- Images use `data-src` and get `width`/`height` to avoid layout shift.
- A sentinel element at the bottom triggers loading the next batch.
- One delegated click listener for the grid.
- The lightbox adds its listeners when it opens and removes them when it closes (use `AbortController`).
- Disconnect observers when they are no longer needed.

**Expected outcome.** In DevTools Network, only visible images (plus a small buffer) load initially. Scrolling loads more. No jank. Write down your before/after numbers in the project README.

**Extension challenges**

- Blur-up placeholders.
- Virtualized rendering (only keep visible rows in the DOM).
- Preload the next image in the lightbox.
- Measure LCP and CLS with Lighthouse and improve them.

---

### Final Project: Production-Style JavaScript Application

**Objective.** Design and build one application that combines everything in this module. This one is **yours to architect**. Make the decisions, write them down, and defend them.

**Pick one brief (or propose your own with similar scope)**

| Brief | Idea |
| --- | --- |
| **Developer Dashboard** | Search GitHub users, view repositories, favorite them, see languages and activity |
| **Learning Tracker** | Courses, lessons, progress, notes, stats, import/export |
| **Mini Storefront** | Product list from an API, search, filters, cart, checkout summary (no real payments) |

**Minimum requirements**

- Written architecture doc in the project README with a diagram (Mermaid is fine)
- ES modules with clear layers: API, state/logic, UI, utilities
- A custom event bus or store with subscribe
- Debounced search with request cancellation
- Parallel and sequential async work, each used where it makes sense
- Consistent error handling, loading states, and empty states
- At least one lazy-loaded feature using dynamic `import()`
- Lazy loaded images
- Persistent state (`localStorage`)
- No memory leaks. Listeners and timers cleaned up
- A short "performance notes" section with real measurements

**Suggested structure**

```text
final-project/
├── index.html
├── README.md                  # architecture, decisions, trade-offs, screenshots
├── css/
└── src/
    ├── main.js
    ├── config.js
    ├── core/
    │   ├── eventBus.js
    │   ├── store.js
    │   └── router.js          # optional hash-based routing
    ├── services/
    │   ├── http.js
    │   └── storage.js
    ├── features/
    │   ├── search/
    │   ├── favorites/
    │   └── details/
    ├── ui/
    │   ├── components/
    │   └── render.js
    └── utils/
        ├── debounce.js
        ├── throttle.js
        └── deepClone.js
```

**Expected outcome.** A project you can demo in two minutes, explain in ten, and honestly say "I designed this myself." If someone asks "why did you structure it like this?" you have an actual answer.

**Extension challenges**

- Hash-based router with deep links (`#/repo/123`).
- Offline support with a service worker.
- Unit tests for pure logic (Vitest or Node's built-in test runner).
- Deploy it (GitHub Pages, Netlify, or Vercel) and add the live link to your README.
- Rebuild the UI layer in React in the next module and compare. Everything else should barely change. That is the point of separating concerns.

---

## 12. Interview Preparation

### 12.1 Concepts you should be able to explain out loud

Try answering without notes. Say it, do not just read it.

| Topic | Be ready to explain |
| --- | --- |
| Scope and hoisting | `var` vs `let` vs `const`, temporal dead zone |
| Closures | A definition, a use case, and the `var` loop bug |
| `this` | The five binding rules, arrow function behavior |
| Prototypes | Prototype chain, `class` as syntax over prototypes |
| Event loop | Call stack, Web APIs, microtasks vs macrotasks |
| Promises | States, chaining, `all` vs `allSettled` vs `race` vs `any` |
| `async/await` | What it compiles down to conceptually, error handling |
| Debounce vs throttle | Difference and use cases |
| Shallow vs deep copy | `structuredClone`, JSON limitations |
| `==` vs `===` | Coercion rules at a basic level |
| Event delegation | Bubbling vs capturing, why delegation helps |
| Memory leaks | Common causes and how to find them |

### 12.2 Coding questions to practice

- Implement `debounce`, `throttle`, `memoize`, `once`
- Implement `Function.prototype.bind`
- Implement `Promise.all`, and a basic `Promise` class if you want a challenge
- Implement `map`, `filter`, `reduce`, `flat`
- Deep clone with circular references
- Flatten a nested array and a nested object
- `curry(fn)` and `compose`/`pipe`
- Build an EventEmitter
- LRU cache
- Predict-the-output questions about the event loop and closures

### 12.3 Website Performance Metrics

The video chapter at [2:36:25](https://www.youtube.com/watch?v=GVdBPJzmwQg&t=9385s) is titled "Website Performance Metrics." I have not verified exactly which metrics it covers, so here is the standard set worth knowing for interviews. Check current definitions at [web.dev](https://web.dev/vitals/) because Google updates them over time.

| Metric | What it measures | Rough idea |
| --- | --- | --- |
| **TTFB** (Time to First Byte) | How fast the server starts responding | Server and network speed |
| **FCP** (First Contentful Paint) | When anything first appears | Perceived "it started loading" |
| **LCP** (Largest Contentful Paint) | When the main content is visible | **Core Web Vital**: loading |
| **INP** (Interaction to Next Paint) | How quickly the page responds to interactions | **Core Web Vital**: responsiveness (replaced FID in 2024) |
| **CLS** (Cumulative Layout Shift) | How much the layout jumps around | **Core Web Vital**: visual stability |

How this module connects to them: lazy loading and code splitting help LCP, debounce/throttle and not blocking the main thread help INP, and setting image dimensions helps CLS.

### 12.4 A realistic note on interviews

- Interviews test explanation as much as correctness. Practice talking while you code.
- If you do not know something, say how you would find out. That is a real skill.
- Projects you can explain deeply beat a long list of tools you cannot.
- Do not memorise answers. Memorised answers fall apart at the first follow-up question.

---

## 13. Completion Checklist

### Watching and understanding

- [ ] Watched the main video, including the performance and architecture parts
- [ ] Read the core concepts section and ran every example
- [ ] Noted the timeline inconsistencies in section 4.3 and checked the playlist

### Concepts (I can explain **and** implement these)

- [ ] Scope chain and hoisting
- [ ] Closures, including the loop bug
- [ ] `this`, `call`, `apply`, `bind`
- [ ] Prototypes, classes, private fields, inheritance
- [ ] Callbacks, promises, async/await, error handling
- [ ] `Promise.all` / `allSettled` / `race` / `any`
- [ ] Fetch, HTTP methods, status codes, and checking `response.ok`
- [ ] Module pattern, IIFE, factory functions
- [ ] Observer pattern
- [ ] Debounce and throttle
- [ ] Intersection Observer and lazy loading
- [ ] Dynamic imports and code splitting
- [ ] DocumentFragment, reflows, event delegation
- [ ] Memory leaks from timers and listeners
- [ ] Separation of concerns
- [ ] Custom `map`, `filter`, `reduce`
- [ ] Shallow vs deep clone
- [ ] Call stack, Web APIs, event loop, microtasks vs macrotasks

### Practice

- [ ] Completed at least 15 of the 20 exercises
- [ ] Can predict event loop output without running the code

### Projects

- [ ] Project 1: Debounced Search
- [ ] Project 2: Event Management System
- [ ] Project 3: Modular Task Manager
- [ ] Project 4: API-Based Dashboard
- [ ] Project 5: Performance-Optimized Image Gallery
- [ ] Final Project: architecture doc, working app, and performance notes
- [ ] Every project has its own README and is pushed to GitHub

### Readiness

- [ ] Can explain every concept above without notes
- [ ] Can structure a small JavaScript app into modules without being told how
- [ ] Debugged at least one real async or `this` bug on my own
- [ ] Ready for React

---

## 14. What's Next: React

The next module focuses heavily on **React**.

Here is the path ahead:

```mermaid
flowchart LR
    A["JavaScript Fundamentals"] --> B["Advanced JavaScript<br/>(you are here)"]
    B --> C["React"]
    C --> D["Node.js"]
    D --> E["Express.js"]
    E --> F["MongoDB"]
    F --> G["MERN Projects"]
    G --> H["PERN Projects"]
    H --> I["Advanced Next.js"]
```

### How this module connects to React

| What you learned here | Where it shows up in React |
| --- | --- |
| Closures | Hooks, stale state bugs, event handlers inside components |
| `this`, arrow functions | Class components, callbacks, understanding why hooks removed the problem |
| Promises, async/await, fetch | Data fetching in `useEffect`, loaders, server actions |
| Debounce, throttle | Search inputs, resize and scroll handlers |
| Observer pattern | State stores, context subscriptions, Redux/Zustand |
| ES modules, separation of concerns | Component files, hooks, services, folder structure |
| Immutability and cloning | State updates (never mutate state directly) |
| Event loop and microtasks | Understanding batching, effects, and render timing |
| Lazy loading, dynamic import | `React.lazy`, Suspense, Next.js `dynamic` |
| Memory leaks, cleanup | `useEffect` cleanup functions |

React is not a replacement for JavaScript. It is a library built on top of JavaScript fundamentals. Every confusing React bug I have seen a learner hit was, underneath, a JavaScript problem: a closure capturing an old value, a mutated object, a promise that was never awaited, a listener that never got removed.

### Why we are heading toward product development now

We have spent the earlier modules on the AI side: Python, ML, deep learning, NLP, GenAI, agents, RAG, MCP, security, fine-tuning, memory, Docker, and AWS. That is a serious foundation.

But a model sitting in a notebook is not a product. Before going deeper into advanced AI engineering, it makes sense to get good at building the **product around it**: the interface, the API, the database, authentication, and deployment. That is what the React, Node.js, Express, MERN, PERN, and Next.js stretch is for.

The point is not to become a "frontend developer instead of an AI engineer." It is to be an AI engineer who can ship the whole thing.

### Before you move on

Do not rush into React with half-finished projects. If any of these feel shaky, fix them now:

1. Closures and `this`
2. Promises, `async/await`, and fetch with proper error handling
3. ES modules and a clean folder structure
4. The event loop (you should be able to predict output)
5. At least Projects 1, 3, and 4 completed independently

Then go break things in React for a while. The learning continues in the next module.

---

> **Reminder:** the goal of this module is to write code, not to collect certificates or watch more videos. Watch the video once, build the projects, and break things until they make sense.