// Command agent-workspace checks out the exact Git revision of its release.
package main

import (
	"fmt"
	"os"
	"os/exec"
	"path/filepath"
	"regexp"
	"strings"
)

const source = "https://github.com/soulbah/agent-workspace.git"

var revision string

func install(target, origin, sha string) error {
	if !regexp.MustCompile("^[0-9a-f]{40}$").MatchString(sha) {
		return fmt.Errorf("missing release revision")
	}
	if err := os.Mkdir(target, 0700); err != nil {
		return err
	}
	for _, args := range [][]string{
		{"init", "--quiet"},
		{"remote", "add", "origin", origin},
		{"fetch", "--quiet", "--depth=1", "--no-tags", "origin", sha},
		{"checkout", "--quiet", "--detach", sha},
	} {
		cmd := exec.Command("git", args...)
		cmd.Dir = target
		cmd.Env = []string{"GIT_TERMINAL_PROMPT=0"}
		for _, entry := range os.Environ() {
			if !strings.HasPrefix(strings.ToUpper(entry), "GIT_") {
				cmd.Env = append(cmd.Env, entry)
			}
		}
		cmd.Stderr = os.Stderr
		if err := cmd.Run(); err != nil {
			return fmt.Errorf("git %s failed. Inspect the incomplete directory %q before retrying: %w", args[0], target, err)
		}
	}
	return nil
}

func main() {
	if len(os.Args) != 2 {
		fmt.Fprintln(os.Stderr, "Usage: agent-workspace NEW_DIRECTORY")
		os.Exit(2)
	}
	if os.Args[1] == "--version" {
		fmt.Println(revision)
		return
	}
	target, err := filepath.Abs(os.Args[1])
	if err == nil {
		err = install(target, source, revision)
	}
	if err != nil {
		fmt.Fprintln(os.Stderr, err)
		os.Exit(1)
	}
	fmt.Printf("Checked out %s. Open %s\n", revision, filepath.Join(target, "docs", "setup.md"))
}
