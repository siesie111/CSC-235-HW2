let clickCount = 0;

const messages = [
    "Example: A student studying >10 hours/week likely has 0 failures!",
    "Example: Students wanting higher education study about 48% more.",
    "Example: A 21-year-old student might have 2-3 failures from repeating grades.",
    "Example: Most students chose their school for course quality.",
    "Click again to see more examples!"
];

const colors = [
    '#e3f2fd',
    '#f3e5f5',
    '#e8f5e9',
    '#fff3e0',
    '#fce4ec'
];

document.getElementById('changeButton').addEventListener('click', function() {
    const messageElement = document.getElementById('message');
    const boxElement = document.getElementById('interactiveBox');
    
    const index = clickCount % messages.length;
    messageElement.textContent = messages[index];
    boxElement.style.backgroundColor = colors[index];
    
    clickCount++;
});
