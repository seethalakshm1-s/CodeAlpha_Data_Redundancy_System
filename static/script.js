const form =
    document.getElementById("recordForm");

const message =
    document.getElementById("message");

const table =
    document.getElementById("recordsTable");

const emptyMessage =
    document.getElementById("emptyMessage");

const totalRecords =
    document.getElementById("totalRecords");

const submitButton =
    document.getElementById("submitButton");



/* =========================
   ADD RECORD
========================= */

form.addEventListener(
    "submit",
    async function(event) {

        event.preventDefault();


        const record = {

            id:
                document
                .getElementById("id")
                .value,

            name:
                document
                .getElementById("name")
                .value
                .trim(),

            email:
                document
                .getElementById("email")
                .value
                .trim(),

            phone:
                document
                .getElementById("phone")
                .value
                .trim(),

            address:
                document
                .getElementById("address")
                .value
                .trim()

        };


        submitButton.disabled = true;

        submitButton.textContent =
            "Checking...";


        try {

            const response =
                await fetch(
                    "/api/add",
                    {
                        method: "POST",

                        headers: {
                            "Content-Type":
                                "application/json"
                        },

                        body:
                            JSON.stringify(record)
                    }
                );


            const result =
                await response.json();


            if (response.ok) {

                showMessage(
                    "✓ " + result.message,
                    "success"
                );

                form.reset();

                await loadRecords();

            }

            else {

                showMessage(
                    "⚠ " + result.message,
                    "error"
                );

            }


        }

        catch (error) {

            console.error(error);

            showMessage(
                "❌ Cannot connect to Flask backend.",
                "error"
            );

        }


        submitButton.disabled = false;

        submitButton.textContent =
            "🔍 Validate & Add Record";

    }
);



/* =========================
   LOAD RECORDS
========================= */

async function loadRecords() {

    try {

        const response =
            await fetch(
                "/api/records"
            );


        if (!response.ok) {

            throw new Error(
                "Failed to load records"
            );

        }


        const records =
            await response.json();


        table.innerHTML = "";


        totalRecords.textContent =
            records.length;


        if (records.length === 0) {

            emptyMessage.style.display =
                "block";

            return;

        }


        emptyMessage.style.display =
            "none";


        records.forEach(
            function(record) {

                const row =
                    document.createElement("tr");


                row.innerHTML = `

                    <td>${escapeHtml(record.id)}</td>

                    <td>${escapeHtml(record.name)}</td>

                    <td>${escapeHtml(record.email)}</td>

                    <td>${escapeHtml(record.phone)}</td>

                    <td>${escapeHtml(record.address)}</td>

                `;


                table.appendChild(row);

            }
        );


    }

    catch (error) {

        console.error(
            "Error loading records:",
            error
        );

        showMessage(
            "❌ Unable to load records from backend.",
            "error"
        );

    }

}



/* =========================
   MESSAGE
========================= */

function showMessage(
    text,
    type
) {

    message.textContent = text;

    message.className =
        "message " + type;

}



/* =========================
   SECURITY
========================= */

function escapeHtml(value) {

    const div =
        document.createElement("div");

    div.textContent =
        value ?? "";

    return div.innerHTML;

}



/* =========================
   INITIAL LOAD
========================= */

loadRecords();