// Step 1: Get references to form and table body
const form = document.getElementById("contactForm");
const tableBody = document.querySelector("#contactTable tbody");


// Step 2: Add event listener for form submission
form.addEventListener("submit", function (event) {
    event.preventDefault(); // stop page reload

    // Step 3: Get values from input fields
    const name = document.getElementById("name").value;
    const email = document.getElementById("email").value;
    const conatact = document.getElementById("number").value;

    console.log(name, email, conatact);
    // Step 4: Create a new row
    const newRow = document.createElement("tr");

    // Step 5: Insert cells into the row
    newRow.innerHTML = `
      <td>${name}</td>
      <td>${email}</td>
      <td>${conatact}</td>
      <td><button class="delete-btn">Delete</button></td>
    `;

    // Step 6: Append row to table body
    tableBody.appendChild(newRow);

    // Step 7: Clear form inputs
    form.reset();

    // Step 8: Add delete functionality
    newRow.querySelector(".delete-btn").addEventListener("click", function () {
        newRow.remove();
    });
});
