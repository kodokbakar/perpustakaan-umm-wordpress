#!/usr/bin/env bash
set -e
export COMPOSE_PROJECT_NAME="${COMPOSE_PROJECT_NAME:-perpustakaan-umm}"

# Resolve script directory to repository/worktree root
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
cd "$ROOT_DIR"

echo "=== Menyiapkan Halaman AI Library Chat Assistant Perpustakaan UMM ==="

# Pastikan container berjalan
docker compose up -d wordpress db

# Pastikan plugin & child theme aktif
docker compose run --rm wpcli wp theme activate hello-elementor-child || true
docker compose run --rm wpcli wp plugin activate elementor umm-library-core || true

# Pastikan halaman parent AI Library dan subpage AI Library Chat ada dan menggunakan template masing-masing
docker compose run --rm wpcli wp eval '
$parent = get_page_by_path("ai-library");
if (!$parent) {
    $parent_id = wp_insert_post([
        "post_title"    => "AI Library UMM",
        "post_name"     => "ai-library",
        "post_status"   => "publish",
        "post_type"     => "page",
        "page_template" => "page-ai-library.php",
    ]);
    echo "Halaman AI Library berhasil dibuat (ID: $parent_id).\n";
} else {
    $parent_id = $parent->ID;
    update_post_meta($parent_id, "_wp_page_template", "page-ai-library.php");
    echo "Halaman AI Library sudah ada (ID: $parent_id). Template dipastikan page-ai-library.php.\n";
}

$chat = get_page_by_path("ai-library/chat");
if (!$chat) {
    $chat_id = wp_insert_post([
        "post_title"    => "AI Library Chat Assistant",
        "post_name"     => "chat",
        "post_parent"   => $parent_id,
        "post_status"   => "publish",
        "post_type"     => "page",
        "page_template" => "page-ai-library-chat.php",
    ]);
    echo "Halaman AI Library Chat berhasil dibuat (ID: $chat_id).\n";
} else {
    update_post_meta($chat->ID, "_wp_page_template", "page-ai-library-chat.php");
    if ($chat->post_parent != $parent_id) {
        wp_update_post([
            "ID"          => $chat->ID,
            "post_parent" => $parent_id,
        ]);
    }
    echo "Halaman AI Library Chat sudah ada (ID: " . $chat->ID . "). Template dipastikan page-ai-library-chat.php.\n";
}
'

# Flush rewrite rules WordPress
docker compose run --rm wpcli wp rewrite flush --hard || true

# Verifikasi respons HTTP 200 pada /ai-library/
echo "=== Verifikasi Halaman AI Library HTTP Status ==="
HTTP_CODE_PORTAL=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:48823/ai-library/)
if [ "$HTTP_CODE_PORTAL" = "200" ]; then
    echo "✓ Halaman AI Library Portal (http://localhost:48823/ai-library/) merespons HTTP 200 OK."
else
    echo "✗ Gagal: Halaman AI Library Portal merespons HTTP $HTTP_CODE_PORTAL"
    exit 1
fi

# Verifikasi respons HTTP 200 pada /ai-library/chat/
echo "=== Verifikasi Halaman AI Library Chat HTTP Status ==="
HTTP_CODE_CHAT=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:48823/ai-library/chat/)
if [ "$HTTP_CODE_CHAT" = "200" ]; then
    echo "✓ Halaman AI Library Chat (http://localhost:48823/ai-library/chat/) merespons HTTP 200 OK."
else
    echo "✗ Gagal: Halaman AI Library Chat merespons HTTP $HTTP_CODE_CHAT"
    exit 1
fi

echo "=== Setup Halaman AI Library Chat Selesai! ==="
