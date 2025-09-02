Object-Oriented Programming (OOPs) Explained (The Simple Way)
Object-Oriented Programming (OOPs) is just a way of organizing code to be more like the real world. Instead of a long list of instructions, you create "objects" that have their own data and behaviors, just like objects in real life.

The goal is to make code more manageable, reusable, and easier to understand.

Let's use our Bank Account example to understand the four main pillars of OOPs.

1. Class & Object
The Simple Idea: A class is a blueprint. An object is the actual thing you build from that blueprint.

Why do we need this?
Imagine you need to create 10,000 bank accounts. Would you write the code for each one from scratch? No. You'd create one blueprint (Class) and then stamp out 10,000 actual accounts (Objects) from it. It's about being efficient.

Real-Life Analogy: A cookie cutter.

Class: The metal cookie cutter itself. It defines the shape (e.g., a star).

Object: The actual cookies you make with the cutter. Each cookie is a separate object, but they all share the same shape defined by the cutter.

In our Bank Example:

The class BankAccount: in the code is the blueprint. It says, "Every bank account in our system will have a number, a holder's name, a balance, and will be able to deposit and withdraw."

When we write johns_account = BankAccount(...), we are using the blueprint to create a real object: John's actual account, with its own specific data (his name, his balance).

2. Encapsulation
The Simple Idea: Keeping an object's data and the methods that work on that data bundled together in a protective shell. You hide the important data so it can't be changed by accident.

Why do we need this?
To protect your data. For a bank account, the balance is critical. You don't want some other part of the program to just change the balance to a million dollars directly. Encapsulation forces you to use safe methods like deposit() and withdraw(), which can have built-in security checks.

Real-Life Analogy: A car engine.

The engine's complex parts (pistons, spark plugs) are the data.

These parts are sealed under the hood (the protective shell).

You, the driver, don't touch the pistons directly. You use a simple interface—the gas pedal and ignition key (the methods)—to interact with the engine safely.

In our Bank Example:

The __balance is hidden inside the object. The __ prefix in Python is a signal that it's private.

You cannot do johns_account.__balance = 1000000. This is blocked.

You must use johns_account.deposit(1000000). This public method is the safe, controlled way to change the balance. It's the protective shell in action.

3. Abstraction
The Simple Idea: Hiding the complex, "how-it-works" details and only showing the simple, necessary controls.

Why do we need this?
To make things easy to use. If you had to understand the entire banking network's transaction logic just to withdraw cash, you'd never use an ATM. Abstraction hides all that complexity so you can perform a simple action.

Real-Life Analogy: A TV remote.

You press the "Power" button. The TV turns on.

You don't need to know about the infrared signals, the circuit boards, the power supply, or how the screen is powered. All that complexity is hidden (abstracted) from you. You are given a very simple interface to work with.

In our Bank Example:

You call johns_account.withdraw(500).

Behind the scenes, the method might be checking the balance, connecting to a database, logging the transaction, and printing a receipt. You don't see or care about those steps. The complexity is hidden. All you know is that you used the simple withdraw command and it worked.

4. Inheritance
The Simple Idea: Creating a new class that is a more specific version of an existing class. The new class automatically gets all the features of the parent class, so you don't have to rewrite them.

Why do we need this?
To reuse code. Banks have many types of accounts: Savings, Checking, Student, etc. They all share common features (like deposit and withdraw). Inheritance lets us define those common features once in a general BankAccount class, and then have the specific account types "inherit" them.

Real-Life Analogy: A bicycle and a mountain bike.

A Mountain Bike is a type of Bicycle.

It inherits all the basic parts of a bicycle: wheels, handlebars, pedals (the Parent Class).

But it also adds its own special features, like suspension and thicker tires (the Child Class). You don't have to re-invent the wheel!

In our Bank Example:

SavingsAccount is a child of BankAccount.

It automatically gets the deposit and withdraw methods from BankAccount for free. We don't write them again.

We just add the new, specific feature: apply_interest(). This is code reuse at its best.

5. Polymorphism
The Simple Idea: The ability for one thing (like a method) to have different behaviors depending on the object it's acting on. The name means "many forms."

Why do we need this?
To write flexible and clean code. Imagine you have a list containing every type of account (SavingsAccount, CheckingAccount). You can loop through them and call account.withdraw() on each one. Polymorphism ensures that the correct version of withdraw is automatically called for each account type, without you needing to write a bunch of if/else statements.

Real-Life Analogy: A "Share" button on your phone.

You click the "Share" button on a photo. It shows options like Email, Text Message, and Instagram.

You click the same "Share" button on a webpage link. It shows options like Email, Text Message, and "Copy Link".

The action is the same ("Share"), but the behavior changes based on the object you are sharing (a photo vs. a link).

In our Bank Example:

Our CheckingAccount has its own special withdraw method that charges an overdraft fee.

The SavingsAccount uses the standard withdraw method from BankAccount.

If we have a list of accounts and call account.withdraw(500) on each one:

When account is a CheckingAccount, the special overdraft version runs.

When account is a SavingsAccount, the normal version runs.

One method name, withdraw(), takes on many forms. That's polymorphism.