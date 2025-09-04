 // Favoritelarga qo'shish funksiyasi
        document.querySelectorAll('.favorite-btn').forEach(button => {
            button.addEventListener('click', function() {
                const icon = this.querySelector('i');
                if (icon.classList.contains('far')) {
                    icon.classList.replace('far', 'fas');
                    icon.classList.add('text-danger');
                } else {
                    icon.classList.replace('fas', 'far');
                    icon.classList.remove('text-danger');
                }
            });
        });

        // Modal o'tish funksiyasi
        const registerModal = document.getElementById('registerModal');
        const loginModal = document.getElementById('loginModal');

        registerModal.addEventListener('show.bs.modal', function () {
            const modalToggle = document.querySelector('[data-bs-target="#registerModal"]');
            if (modalToggle && modalToggle.getAttribute('data-bs-from-login')) {
                const customerTab = new bootstrap.Tab(document.querySelector('#customer-tab'));
                customerTab.show();
            }
        });

        // Savatga qo'shish funksiyasi
        document.querySelectorAll('.btn-outline-primary').forEach(button => {
            if (button.textContent.includes('Savatga')) {
                button.addEventListener('click', function() {
                    alert('Mahsulot savatga qo\'shildi!');
                });
            }
        });