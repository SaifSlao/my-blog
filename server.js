


const express = require('express');
const Datastore = require('nedb-promises');
const app = express();
const db = Datastore.create({ filename: 'database.db', autoload: true });

app.use(express.json());
app.use(express.static('public'));

// كلمة المرور الخاصة بك (غيرها كما تحب)
const MY_PASSWORD = "123"; 

app.get('/api/posts', async (req, res) => {
    const posts = await db.find({}).sort({ date: -1 });
    res.json(posts);
});

app.post('/api/posts', async (req, res) => {
    const { title, content, password } = req.body;

    // التأكد من كلمة المرور
    if (password !== MY_PASSWORD) {
        return res.status(403).json({ message: "خطأ: ليس لديك صلاحية للنشر!" });
    }

    await db.insert({ title, content, date: Date.now() });
    res.json({ message: "تم النشر بنجاح!" });
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`🚀 السيرفر شغال على المنفذ: ${PORT}`);
});

