# Assignment – Objects in JavaScript
---
### Section 1: What Is an Object?
1. Create an object named `book` with three properties: `title`, `author`, and `pages`.
2. Create an object that stores a string, a number, and a boolean value.
3. Create an object named `person` that contains a string, a number, a boolean, an array, and a nested object.
4. Create an object that includes all six types of values: string, number, boolean, array, nested object, and a method.
5. Write an object named `student` that has a method returning a greeting message using the student’s name.

---
  
// 1. Create an object named book with three properties
const book = {
    title: "JavaScript Basics",
    author: "John Smith",
    pages: 250
};

console.log(book);


// 2. Create an object that stores a string, a number, and a boolean
const data = {
    name: "Rahul",
    age: 18,
    isStudent: true
};

console.log(data);


// 3. Create an object named person containing a string, a number, a boolean, an array, and a nested object
const person = {
    name: "Aman",
    age: 20,
    isStudent: true,
    hobbies: ["reading", "coding", "gaming"],
    address: {
        city: "Ahmedabad",
        state: "Gujarat"
    }
};

console.log(person);


// 4. Create an object that includes all six types of values
const employee = {
    name: "Riya",
    salary: 50000,
    isWorking: true,
    skills: ["HTML", "CSS", "JavaScript"],
    address: {
        city: "Surat",
        country: "India"
    },
    greet: function() {
        return "Hello!";
    }
};

console.log(employee);


// 5. Create a student object with a method returning a greeting using the student's name
const student = {
    name: "Krishna",
    age: 18,
    greet: function() {
        return "Hello, my name is " + this.name;
    }
};

console.log(student.greet());

// ==============================================================================================================

### Section 2: Why Do We Need Objects?
1. Convert these three variables into one object: `name = "Rahul"`, `age = 20`, `city = "Delhi"`.
2. Create one object to store details of a product (name, price, and availability).
3. Explain in one or two lines why using an object is better than using many separate variables.
4. Create objects for a student and a book. Show how related data is grouped together.
5. Given five separate variables about a car, convert them into a single well-structured object.

---

  // Q1

  // 1. Convert three separate variables into one object
const person = {
    name: "Rahul",
    age: 20,
    city: "Delhi"
};

console.log(person);


// 2. Create one object to store product details
const product = {
    name: "Laptop",
    price: 50000,
    available: true
};

console.log(product);


// 3. Why are objects better than separate variables?
// Objects group related data together in one place.
// They make data easier to organize, access, and manage.


// 4. Create objects for a student and a book
const student = {
    name: "Aman",
    age: 18,
    course: "B.Tech",
    college: "ABC College"
};

const book = {
    title: "JavaScript Basics",
    author: "John Smith",
    pages: 250
};

console.log(student);
console.log(book);


// 5. Convert five separate car variables into a single object
const car = {
    brand: "Toyota",
    model: "Fortuner",
    year: 2024,
    color: "Black",
    price: 3500000
};

console.log(car);

  // ================================================================================================

### Section 3: Creating Objects
1. Create a student object using object literal syntax.
2. Create an empty object using `new Object()` and add three properties to it.
3. Create a constructor function named `Car` that accepts `brand` and `model`, then create two car objects using it.
4. Create the same employee data once using object literal and once using a constructor function.
5. Create three student objects using a constructor function and store them in an array.

---
// 1. Create a student object using object literal syntax
const student1 = {
    name: "Rahul",
    age: 18,
    course: "B.Tech"
};

console.log(student1);


// 2. Create an empty object using new Object() and add three properties
const student2 = new Object();

student2.name = "Aman";
student2.age = 19;
student2.city = "Delhi";

console.log(student2);


// 3. Create a constructor function named Car and create two car objects
function Car(brand, model) {
    this.brand = brand;
    this.model = model;
}

const car1 = new Car("Toyota", "Fortuner");
const car2 = new Car("Honda", "City");

console.log(car1);
console.log(car2);


// 4. Create the same employee data using object literal and constructor function

// Using object literal
const employee1 = {
    name: "Riya",
    age: 25,
    salary: 50000
};

console.log(employee1);

// Using constructor function
function Employee(name, age, salary) {
    this.name = name;
    this.age = age;
    this.salary = salary;
}

const employee2 = new Employee("Riya", 25, 50000);

console.log(employee2);


// 5. Create three student objects using a constructor function and store them in an array
function Student(name, age, course) {
    this.name = name;
    this.age = age;
    this.course = course;
}

const student3 = new Student("Rahul", 18, "B.Tech");
const student4 = new Student("Priya", 19, "BCA");
const student5 = new Student("Aman", 20, "B.Sc");

const students = [student3, student4, student5];

console.log(students);
