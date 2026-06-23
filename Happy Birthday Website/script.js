const characters = {

    sylus: {

        title: "SYLUS",
        backgroundImage: "images/sylusbox.jpg",
        textColor: "#f7eded",
        titleColor: "#f8f0f0",
        message: `
        Ofcourse I know what day today is Kitten. You reminded me about it multiple times for several months. I couldn't forget it even if I wanted to. Either way, the other days aren't as important as your birthday. And let's say you didn't remind me, I would still remember it. You can cross "receiving a gift from Sylus" off today's to do list. I prepared it just for you. I'll make sure you sleep in everyday and wake up whenever you want. Happy Birthday, Kitten.
        `
    },

    scar: {

        title: "SCAR",
        backgroundImage: "images/scarbox.jpg",
        textColor: "#f4ecec",
        titleColor: "#fae9e8",
        message: `
        Strange, isn't it? How the passage of time only seems to make you more… captivating. Another year etched into your skin, another chapter written behind those eyes. Tell me—how do you do it? Wear both light and shadow so elegantly? Even the stars envy you. I can tell.Happy birthday. I don’t give those words to just anyone. But you... you’ve made an impression even I can’t ignore. If you wish… I could show you what eternity feels like, just for tonight.`
    },

    blade: {
        
        title: "BLADE",
        backgroundImage: "images/bladebox.jpg",
        textColor: "#fff5f5",      
        titleColor: "#fef8f8",
        message: `
        Another year… Still alive. Still walking forward. That’s something. Happy birthday. Don’t waste it.The world doesn't hand out mercy. You take what matters and hold on. You’ve made it this far. Keep going `
    },


    neuvillette: {
        title: "NEUVILLETTE",
        backgroundImage: "images/neuvibox.jpg",
        textColor: "#f8f3f3",
        titleColor: "#fef5f5",
        message: `
        Ah, so it's your birthday. Happy Birthday. I do not know if rain is in the forecast today, but let me see what I can do.`
    },

    wriothesley: {
        title: "WRIOTHESLEY",
        backgroundImage: "images/wriothesleybox.jpg",
        textColor: "#faf1f1",
        titleColor: "#fef8f8",
        message: `
        Our tradition says that all children of Fontaine are born amid their parents' wishes and blessings, but I'd like to think that all children are born from such wonderful feelings. Anything that I can say to celebrate your birth would feel a little trivial next to that, right? Unfortunately, I won't be able to reduce your prison sentence if you were to commit a crime — the only thing I would be able to pull off would be a special Welfare Meal for your birthday dinner. With all that in mind, why don't you try to respect the law a bit more around your birthday, so we'll be able to celebrate somewhere nice on the surface?`
    },

    night: {
        title: "NIGHTWING",
        backgroundImage: "images/nightbox.jpg",
        textColor: "#fef9f9",
        titleColor: "#fbf5f5",
        message: `
        Happy Birthday, beautiful. I know birthdays are supposed to be about cake, gifts, and everyone reminding you how special you are, but I hope today gives you something even better—a chance to see yourself the way I see you. You're one of the strongest, kindest, and most incredible people I've ever known. You make people feel safe, understood, and cared for without even trying. You bring light into rooms you walk into and leave things better than you found them. Life gets messy sometimes, and neither of us has all the answers, but one thing I'm sure about is how grateful I am that you're in my life. Every laugh, every late-night conversation, every moment with you has become something I wouldn't trade for anything. So today, I hope you're surrounded by love, happiness, and all the things that make you smile. You deserve every good thing that comes your way.`
    },
    
    zuko: {
        title: "ZUKO",
        backgroundImage: "images/zukobox.jpg",
        textColor: "#fdf7f7",
        titleColor: "#fffafa",
        message: `
        Happy Birthday. I'm not good at saying things like this, but I'll try. You make my life better in ways I don't always know how to explain. You've been there for me, believed in me, and reminded me that there's always a way forward, even on the hardest days. I admire your strength, your kindness, and the way you never stop being yourself. I hope today brings you all the happiness you deserve—and for once, I hope you take the time to enjoy it. Happy Birthday.`
    },

    dan: {
        title: "DAN HENG",
        backgroundImage: "images/danbox.jpg",
        textColor: "#fdf7f7",
        titleColor: "#fdf7f7",
        message: `Its time already? It was only 2 years ago when you joined us. Happy birthday. You’ve made it through a lot. I hope this year brings you clarity, strength… and peace. You don’t need to carry everything alone. If you ever need someone to walk beside you… you know where to find me. Me and March will do all your chores. Enjoy today. You’ve earned it.`
    }
};

/* OPEN DECK */

function openDeck(){

    document.getElementById("homePage")
        .style.display = "none";

    document.getElementById("deckPage")
        .style.display = "block";
}

function showCharacter(character, card) {

    const data = characters[character];

    const wrapper =
        card.parentElement;

    const panel =
        wrapper.querySelector(".message-panel");

    // Close same card if already open
    if (panel.classList.contains("active")) {

        panel.classList.remove("active");

        wrapper.classList.remove("active");

        return;
    }

    // Close all other panels
    document.querySelectorAll(".message-panel")
        .forEach(p => {

            p.classList.remove("active");
        });

    document.querySelectorAll(".character-wrapper")
        .forEach(w => {

            w.classList.remove("active");
        });

    // Fill panel content
    panel.innerHTML = `
        <h2>${data.title}</h2>
        <p>${data.message}</p>
    `;

    // Apply custom styling
    panel.style.backgroundImage =
        `url(${data.backgroundImage})`;

    panel.style.backgroundSize =
        data.imagesize || "cover";

    panel.style.backgroundPosition =
        "center";

    panel.style.backgroundRepeat =
        "no-repeat";

    panel.style.color =
        data.textColor;

    panel.style.textAlign =
        data.align || "center";

    panel.querySelector("h2").style.color =
        data.titleColor;

    // Open panel
    panel.classList.add("active");

    // Bring this card to front
    wrapper.classList.add("active");
}