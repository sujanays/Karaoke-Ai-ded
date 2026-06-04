const readline = require("readline");
const { spawn } = require("child_process");

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

rl.question("Enter video/audio URL: ", (url) => {

    const py = spawn("python", ["downloader.py", url]);

    py.stdout.on("data", (data) => {
        process.stdout.write(data.toString());
    });

    py.stderr.on("data", (data) => {
        process.stderr.write(data.toString());
    });

    py.on("close", (code) => {
        console.log(`\nProcess finished with code ${code}`);
        rl.close();
    });

});