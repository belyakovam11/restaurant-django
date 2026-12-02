document.querySelectorAll('.table-seat').forEach((seat) => {
  seat.addEventListener('click', () => {
    document.querySelectorAll('.table-seat').forEach((item) => item.classList.remove('selected'));
    seat.classList.add('selected');
    const select = document.querySelector('#id_table');
    if (select) select.value = seat.dataset.table;
  });
});

const ratingInput = document.querySelector('#id_rating');
document.querySelectorAll('.star-picker button').forEach((button) => {
  button.addEventListener('click', () => {
    const rating = button.dataset.rating;
    if (ratingInput) ratingInput.value = rating;
    document.querySelectorAll('.star-picker button').forEach((item) => item.classList.remove('active'));
    button.classList.add('active');
  });
});
