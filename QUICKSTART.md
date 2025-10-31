# 🚀 QUICK START GUIDE - Exercise 2

## ⚡ Fastest Way to Complete Exercise 2

### 1. Download Files (1 minute)

Download all files from the outputs folder to your local machine in a directory called `exercise2/`

### 2. Run Everything (5-10 minutes)

```bash
cd exercise2
python run_all.py
```

That's it! The script will:
- ✅ Install dependencies automatically
- ✅ Run baseline coverage (Part 1)
- ✅ Generate improved tests with LLM (Part 2)  
- ✅ Inject bugs and test detection (Part 3)
- ✅ Create final report

### 3. Get Your Report (1 minute)

Open `EXERCISE2_REPORT.md` and convert to PDF:

**Option A: Online (Easiest)**
1. Open https://md2pdf.netlify.app
2. Paste the markdown content
3. Click "Convert to PDF"
4. Download

**Option B: VS Code**
1. Install "Markdown PDF" extension
2. Open EXERCISE2_REPORT.md
3. Right-click → "Markdown PDF: Export (pdf)"

**Option C: Pandoc (if installed)**
```bash
pandoc EXERCISE2_REPORT.md -o EXERCISE2_REPORT.pdf
```

### 4. View Coverage Reports

Open in browser:
```bash
open htmlcov_baseline/index.html
```

This shows interactive line-by-line coverage with red/green highlighting!

---

## 📋 What You Get

### Files Generated:
- ✅ `EXERCISE2_REPORT.md` - Your complete report
- ✅ `test_improved.py` - All generated tests
- ✅ `htmlcov_baseline/` - Interactive coverage visualization
- ✅ Multiple JSON files with detailed results

### Report Includes:
- ✅ Part 1: Baseline coverage table (all 10 problems)
- ✅ Part 2: Iterative improvement with prompts & results
- ✅ Part 3: Bug injection analysis with conclusions

---

## 🎯 Key Features

1. **No Manual Work**: Everything is automated
2. **Works Offline**: Uses mock tests if no API key
3. **Professional Output**: Publication-ready reports
4. **Complete Coverage**: All assignment requirements met

---

## 🐛 Troubleshooting

**"Module not found"?**
```bash
pip install pytest pytest-cov coverage --break-system-packages
```

**"Permission denied"?**
```bash
chmod +x run_all.py
python run_all.py
```

**Want to customize?**
- Edit `selected_problems.json` to choose different problems
- Edit convergence criteria in `test_generator.py`
- Add more bugs in `bug_injector.py`

---

## 📝 Assignment Submission Checklist

- [ ] PDF report generated from EXERCISE2_REPORT.md
- [ ] Report includes all 3 parts with tables/data
- [ ] GitHub link included in report
- [ ] Coverage reports accessible in repo
- [ ] Test files (baseline + improved) committed

---

## ⏱️ Time Breakdown

- **Setup & Run:** 5-10 minutes
- **Review Output:** 5 minutes  
- **Convert to PDF:** 1 minute
- **Total:** ~15 minutes

---

## 💡 Pro Tips

1. **Run once to see results** - understand what's happening
2. **Check htmlcov reports** - see exactly what's covered
3. **Read the conclusions** - they link coverage to fault detection
4. **Customize if needed** - all code is well-commented

---

## 🔗 Resources

- **Repository:** https://github.com/Kasyap3/520_Asg1
- **Full README:** README_EXERCISE2.md
- **Assignment PDF:** 520_Exercise2.pdf (uploaded)

---

## ✨ Ready?

```bash
python run_all.py
```

Press Enter at each prompt to continue. Takes 5-10 minutes total!

---

**Need Help?** Check README_EXERCISE2.md for detailed documentation.
