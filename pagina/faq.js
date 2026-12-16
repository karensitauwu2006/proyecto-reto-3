const preguntas = [
  [
    "Which part of our service do you like most?",
    "I like the customer service because the staff are friendly and helpful.",
  ],
  [
    "What do you like about our digital platform?",
    "I like the design because it is simple and easy to use.",
  ],
  [
    "Which service feature do you use most often?",
    "I use the appointment booking feature most often.",
  ],
  [
    "Would you prefer to use our service on a phone, a computer, or another device?",
    "I would prefer to use my phone because it is more convenient.",
  ],
  [
    "Could you tell us what worked well during your last visit?",
    "The platform worked correctly, and I found the information I needed quickly.",
  ],
  [
    "Which part of our service do you dislike most?",
    "I dislike the long waiting times.",
  ],
  [
    "How easy is it to find information on our platform: very easy, easy, neither easy nor difficult, difficult, or very difficult?",
    "It is very easy to find information.",
  ],
  [
    "Have you had any problems using our online form?",
    "Yes, sometimes the form takes too long to load.",
  ],
  [
    "What made your last experience difficult, if anything?",
    "Nothing made my last experience difficult.",
  ],
  [
    "How often do you need help to complete a task on our platform?",
    "I rarely need help to complete a task.",
  ],
  [
    "What do you expect from a good service like ours?",
    "I expect friendly staff, quick responses, and clear information.",
  ],
  [
    "How soon would you like to receive a first reply to a support request?",
    "I would like to receive a reply within 24 hours.",
  ],
  [
    "Which is more important to you: a fast first reply or a detailed first reply?",
    "A detailed first reply is more important to me.",
  ],
  [
    "If we added one new feature, what would you choose?",
    "I would choose a live chat feature.",
  ],
  [
    "What would make you more likely to use our service again?",
    "Faster responses and shorter waiting times.",
  ],
  [
    "Did you experience a service problem during your most recent visit?",
    "No, I did not experience any problems.",
  ],
  [
    "If you experienced a problem, could you describe what happened without sharing private details?",
    "I did not experience any problems during my last visit.",
  ],
  [
    "If you reported a problem, how did you contact us?",
    "I did not report a problem.",
  ],
  [
    "If you reported a problem, has it been resolved?",
    "This does not apply to me because I did not report a problem.",
  ],
  [
    "How satisfied are you with the way we handled your most recent complaint?",
    "I have not made any complaints.",
  ],
  [
    "How clear are the communication department’s messages: very clear, clear, neither clear nor unclear, unclear, or very unclear?",
    "The messages are very clear.",
  ],
  [
    "Would you rather receive service updates by email, text message, or another method?",
    "I would rather receive updates by email.",
  ],
  [
    "How often would you like to receive general service news?",
    "I would like to receive service news once a month.",
  ],
  [
    "Did the communication department give you the information you needed in its last reply?",
    "Yes, they gave me all the information I needed.",
  ],
  [
    "How could the communication department improve its messages?",
    "They could use simpler language and shorter messages.",
  ],
];

const faq = document.querySelector(".faq");

preguntas.forEach(([pregunta, respuesta]) => {
  const details = document.createElement("details");
  const summary = document.createElement("summary");
  const p = document.createElement("p");

  details.setAttribute("name", "faq");

  summary.textContent = pregunta;
  p.textContent = respuesta;

  details.append(summary, p);
  faq.appendChild(details);
});

// meter el link desde aqui para que aparezca justo debajo de todas las preguntas
let repo_link = document.createElement("a");
repo_link.href = "https://github.com/karensitauwu2006/proyecto-reto-3.git";
repo_link.textContent = "link al repo";
repo_link.style.color = "white";
repo_link.style.textDecoration = "none";
repo_link.style.background = "#2229";
repo_link.style.padding = "10px 30px";
repo_link.style.marginRight = "665px";
faq.appendChild(repo_link);
