let fields = [];

function addField() {
    const container = document.getElementById("fields_container");

    const index = fields.length;

    const div = document.createElement("div");
    div.className = "field-row";

    div.innerHTML = `
        <input type="text" placeholder="Label" id="label_${index}">
        <select id="type_${index}">
            <option value="text">Text</option>
            <option value="number">Number</option>
            <option value="date">Date</option>
            <option value="password">Password</option>
        </select>
    `;

    container.appendChild(div);

    fields.push(index);
}

function createForm() {
    const formName = document.getElementById("form_name").value;

    let fieldData = [];

    fields.forEach(i => {
        fieldData.push({
            label: document.getElementById(`label_${i}`).value,
            field_type: document.getElementById(`type_${i}`).value,
            order: i
        });
    });

    axios.post("/api/", {
        name: formName,
        fields: fieldData
    }, {
        headers: {
            Authorization: "Bearer " + localStorage.getItem("access")
        }
    })
        .then(response => {
            alert("Form Created!");
            loadForms();
        })
        .catch(error => {
            alert("Error creating form");
        });
}

function loadForms() {
    axios.get("/api/", {
        headers: {
            Authorization: "Bearer " + localStorage.getItem("access")
        }
    })
        .then(response => {
            const list = document.getElementById("forms_list");
            list.innerHTML = "";

            response.data.forEach(form => {
                list.innerHTML += `
                <div>
                    ${form.name}
                    <button onclick="deleteForm(${form.id})">Delete</button>
                </div>
            `;
            });
        });
}

function deleteForm(id) {
    axios.delete(`/api/forms/${id}/`, {
        headers: {
            Authorization: "Bearer " + localStorage.getItem("access")
        }
    })
        .then(() => {
            loadForms();
        });
}

window.onload = function () {
    loadForms();
};