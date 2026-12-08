// dice-roller: rolls dice over HTTP. Listens on :9090.
// GET /roll?dice=3&sides=6
package main

import (
	"encoding/json"
	"log"
	"math/rand"
	"net/http"
	"os"
	"strconv"
)

func main() {
	http.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
		host, _ := os.Hostname()
		json.NewEncoder(w).Encode(map[string]any{"service": "dice-roller", "message": os.Getenv("APP_MESSAGE"), "uid": os.Getuid(), "hostname": host})
	})
	http.HandleFunc("/roll", func(w http.ResponseWriter, r *http.Request) {
		n, _ := strconv.Atoi(r.URL.Query().Get("dice"))
		s, _ := strconv.Atoi(r.URL.Query().Get("sides"))
		if n < 1 || n > 20 {
			n = 1
		}
		if s < 2 || s > 100 {
			s = 6
		}
		rolls, total := make([]int, n), 0
		for i := range rolls {
			rolls[i] = rand.Intn(s) + 1
			total += rolls[i]
		}
		json.NewEncoder(w).Encode(map[string]any{"rolls": rolls, "total": total})
	})
	http.HandleFunc("/health", func(w http.ResponseWriter, r *http.Request) { w.Write([]byte(`{"status":"ok"}`)) })
	log.Println("dice-roller listening on :9090")
	log.Fatal(http.ListenAndServe(":9090", nil))
}
