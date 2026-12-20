package main

import (
	"os"
	"os/exec"
	"path/filepath"
	"strings"
	"testing"
)

func TestInstall(t *testing.T) {
	dir := t.TempDir()
	target := filepath.Join(dir, "workspace with spaces")
	git := func(args ...string) string {
		t.Helper()
		cmd := exec.Command("git", args...)
		cmd.Dir = dir
		out, err := cmd.CombinedOutput()
		if err != nil {
			t.Fatalf("%v: %s", err, out)
		}
		return strings.TrimSpace(string(out))
	}
	git("init", "-q")
	commit := func(value string) {
		if err := os.WriteFile(filepath.Join(dir, "README.md"), []byte(value), 0600); err != nil {
			t.Fatal(err)
		}
		git("add", "README.md")
		git("-c", "user.name=Fixture", "-c", "user.email=test@example.invalid", "-c", "commit.gpgsign=false", "commit", "-qm", value)
	}
	commit("release")
	sha := git("rev-parse", "HEAD")
	commit("later")
	if install(target, dir, "main") == nil {
		t.Fatal("accepted a moving branch")
	}
	if err := install(target, dir, sha); err != nil {
		t.Fatal(err)
	}
	if install(target, dir, sha) == nil {
		t.Fatal("overwrote existing checkout")
	}
	if git("-C", target, "rev-parse", "HEAD") != sha || git("-C", target, "status", "--porcelain") != "" {
		t.Fatal("unexpected checkout")
	}
}
