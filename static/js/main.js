
document.addEventListener("DOMContentLoaded", function () {

    // SIDEBAR MENU
    const menuToggle = document.getElementById("menuToggle");
    const sidebar = document.getElementById("sidebar");
    const appLayout = document.querySelector(".app-layout");

    if (menuToggle && sidebar) {
        menuToggle.addEventListener("click", function (event) {
            event.stopPropagation();

            if (window.innerWidth <= 768) {
                sidebar.classList.toggle("active");
            } else if (appLayout) {
                appLayout.classList.toggle("sidebar-collapsed");
            }

            const isOpen = window.innerWidth <= 768
                ? sidebar.classList.contains("active")
                : !(appLayout && appLayout.classList.contains("sidebar-collapsed"));

            menuToggle.setAttribute("aria-expanded", String(isOpen));
        });

        document.addEventListener("click", function (event) {
            if (
                window.innerWidth <= 768 &&
                !sidebar.contains(event.target) &&
                !menuToggle.contains(event.target)
            ) {
                sidebar.classList.remove("active");
                menuToggle.setAttribute("aria-expanded", "false");
            }
        });

        window.addEventListener("resize", function () {
            if (window.innerWidth > 768) {
                sidebar.classList.remove("active");
            } else if (appLayout) {
                appLayout.classList.remove("sidebar-collapsed");
            }
        });
    }

    // FILE UPLOAD
    const fileInput = document.getElementById("python_file");
    const fileName = document.getElementById("fileName");

    if (fileInput) {
        fileInput.addEventListener("change", function () {
            const file = this.files[0];

            if (!file) {
                if (fileName) fileName.textContent = "No file selected";
                return;
            }

            if (!file.name.toLowerCase().endsWith(".py")) {
                alert("Please select a Python (.py) file.");
                this.value = "";
                if (fileName) fileName.textContent = "No file selected";
                return;
            }

            if (file.size > 1024 * 1024) {
                alert("File size must not exceed 1 MB.");
                this.value = "";
                if (fileName) fileName.textContent = "No file selected";
                return;
            }

            if (fileName) fileName.textContent = file.name;
        });
    }

    // CHARACTER COUNTER
    const sourceCode = document.getElementById("source_code");
    const characterCount = document.getElementById("characterCount");

    function updateCharacterCount() {
        if (sourceCode && characterCount) {
            characterCount.textContent =
                sourceCode.value.length + " characters";
        }
    }

    if (sourceCode) {
        sourceCode.addEventListener("input", updateCharacterCount);
        updateCharacterCount();
    }

    // CLEAR EDITOR
    const clearCode = document.getElementById("clearCode");

    if (clearCode && sourceCode) {
        clearCode.addEventListener("click", function () {
            sourceCode.value = "";
            updateCharacterCount();
            sourceCode.focus();
        });
    }

    // FORM VALIDATION
    const scannerForm = sourceCode ? sourceCode.closest("form") : null;

    if (scannerForm) {
        scannerForm.addEventListener("submit", function (event) {
            const hasCode = sourceCode && sourceCode.value.trim().length > 0;
            const hasFile = fileInput && fileInput.files.length > 0;

            if (!hasCode && !hasFile) {
                event.preventDefault();
                alert("Please paste Python code or upload a Python file.");
            }
        });
    }

    // TABLE SEARCH AND STATUS FILTER
    function setupTableFilter(tableId, searchId, statusId, emptyId) {
        const table = document.getElementById(tableId);
        const search = document.getElementById(searchId);
        const status = document.getElementById(statusId);
        const emptyMessage = document.getElementById(emptyId);

        if (!table) return;

        const rows = Array.from(table.querySelectorAll("tbody tr"));

        function filterRows() {
            const searchValue = search ? search.value.toLowerCase().trim() : "";
            const statusValue = status ? status.value.toLowerCase() : "";

            let visibleCount = 0;

            rows.forEach(function (row) {
                const rowText = row.textContent.toLowerCase();
                const matchesSearch = rowText.includes(searchValue);
                const matchesStatus = !statusValue || rowText.includes(statusValue);

                const visible = matchesSearch && matchesStatus;

                row.style.display = visible ? "" : "none";

                if (visible) visibleCount++;
            });

            if (emptyMessage) {
                emptyMessage.hidden = visibleCount !== 0;
            }
        }

        if (search) search.addEventListener("input", filterRows);
        if (status) status.addEventListener("change", filterRows);
    }

    setupTableFilter(
        "historyTable",
        "historySearch",
        "historyStatusFilter",
        "historyNoResults"
    );

    setupTableFilter(
        "reportsTable",
        "reportsSearch",
        "reportsStatusFilter",
        "reportsNoResults"
    );

});
