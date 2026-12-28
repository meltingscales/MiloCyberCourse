# Getting updates (new lessons and fixes)

[README](../README.md) › [Start here](START-HERE.md) › **Getting updates**

New lessons and fixes appear in the original course on GitHub (`meltingscales/MiloCyberCourse`, called **[upstream](../courses/course0-computerFoundations/GLOSSARY.md#upstream)**).
Your copy (your **[fork](../courses/course0-computerFoundations/GLOSSARY.md#fork)**) doesn't update by itself.
Do this whenever your mentor says new material is out.

The [course website](https://meltingscales.github.io/MiloCyberCourse/) always shows the newest lessons. If a lesson is there but its folder isn't on your PC, it's time to do these steps.

**Time:** about 10 minutes.

## Steps

1. **Save your own work first.** In GitHub Desktop, commit and push anything you've changed (see [Checking your work](CHECKING-YOUR-WORK.md#on-github-automatic-every-time-you-upload)).
2. **Update your copy on GitHub.** Open your copy of the course on github.com, click **Sync fork**, then **Update branch**.
3. **Bring the update to your PC.** In GitHub Desktop, click **Fetch origin**, then **Pull origin**.
4. **See what's new.** Run `py -m pytest` in the VS Code terminal: new lessons show up as TODO.

## If GitHub says there's a conflict

A [merge conflict](../courses/course0-computerFoundations/GLOSSARY.md#merge-conflict) happens when the course changed a file that you've also changed,
for example when a hint was fixed in a lesson you've already solved. It's normal and fixable, and nothing is lost.

If **Sync fork** offers to *discard your commits*, **don't click it**. Ask your mentor instead.

If GitHub Desktop shows conflicted files:

1. Click **Open in Visual Studio Code** next to each file. VS Code highlights each conflict with buttons above it:
   * **Accept Current Change** = *your* version, **Accept Incoming Change** = *the course's* version.
   * In a lesson file you solved: keep **your** answer (and take the course's fixes to comments and hints if you can).
   * In `grader/`, `scripts/`, `.github/`, `guide/` and any `README.md`: take **the course's** version. You don't edit those.
2. Save the file. When GitHub Desktop shows no conflicts left, click **Continue merge**, then **Push origin**.
3. Unsure? Click **Abort merge** in GitHub Desktop: everything goes back to how it was. Then ask your mentor.

<details>
<summary><b>The command-line way</b> (taught in course6, lesson 6i; this is what you'd do at a job)</summary>

[Lesson 6i](../courses/course6-git/6i_github/README.md) explains every line.

```bash
# one time only: tell git where upstream is
git remote add upstream https://github.com/meltingscales/MiloCyberCourse.git
git remote -v                      # origin = your fork, upstream = the original

# every time you want new material
git status                         # must be clean: commit your work first!
git fetch upstream                 # download what's new (changes nothing yet)
git log --oneline main..upstream/main   # see what's coming
git merge --no-edit upstream/main  # bring it into your branch
git push                           # update your fork on GitHub
```

On a conflict: `git status` lists the conflicted files. Fix each one as above, and make sure no
`<<<<<<<`, `=======` or `>>>>>>>` lines are left. Then `git add <the files>`, `git commit`, and `git push`.
`git merge --abort` puts everything back the way it was before the merge.

</details>

---

← [When you're stuck](WHEN-YOU-ARE-STUCK.md) · Back to the **[course list →](../courses/README.md)**
