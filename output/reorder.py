with open(r'C:\Users\SuperNatural1\Code\CODE\styling\output\mens-moment.html', 'r', encoding='utf-8') as f:
    content = f.read()

# ─────────────────────────────────────────────
# 1. 공감 유도에서 전환 서사 제거 → Pain 끝나면 바로 섹션 닫기
# ─────────────────────────────────────────────
old_pain_end = (
    "      </div>\n"
    "    </div>\n"
    "\n"
    "    <!-- 전환 서사 -->\n"
    "    <div class=\"reveal max-w-2xl mx-auto\">\n"
    "      <div class=\"glass-card rounded-2xl p-8 border border-brand-primary/20\">\n"
    "        <p class=\"text-zinc-400 text-sm text-center mb-6 tracking-wider uppercase\">저희가 다른 이유</p>\n"
    "        <h3 class=\"text-xl md:text-2xl font-black text-center mb-6\">편법이 아닌<br/><span class=\"text-brand-primary\">진짜 매력</span>을 만듭니다.</h3>\n"
    "        <div class=\"space-y-4 text-[15px] text-zinc-200 leading-[1.85] text-center\">\n"
    "          <p><span class=\"text-zinc-500 font-bold\">화술 X&nbsp;&nbsp;멘트 X</span></p>\n"
    "          <p>보는 순간 마음이 움직이는<br/><strong class=\"text-white\">외적 매력과 이미지</strong>를 설계합니다.</p>\n"
    "          <p>말 한 마디 없이<br/><strong class=\"text-white\">먼저 연락이 오는 상태</strong>를 만듭니다.</p>\n"
    "        </div>\n"
    "      </div>\n"
    "    </div>\n"
    "  </div>\n"
    "</section>"
)
new_pain_end = (
    "      </div>\n"
    "    </div>\n"
    "  </div>\n"
    "</section>"
)
assert old_pain_end in content, "ERROR: pain_end not found"
content = content.replace(old_pain_end, new_pain_end, 1)
print("Step 1 done")

# ─────────────────────────────────────────────
# 2. 타겟 대상 섹션에서 6개 인용 제거
# ─────────────────────────────────────────────
old_target_end = (
    "    </div>\n"
    "\n"
    "    <!-- After 결과 인용문 -->\n"
    "    <div class=\"reveal text-center mb-8\">\n"
    "      <p class=\"text-zinc-500 text-sm tracking-wider uppercase\">실제 고객 후기에서 뽑은 한 마디</p>\n"
    "    </div>\n"
    "    <div class=\"grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-3\">\n"
    "      <div class=\"reveal glass-card rounded-xl p-4\">\n"
    "        <p class=\"text-zinc-300 text-sm leading-relaxed\">\"사진 바꾸고 나서 옛날 여사친한테 카톡 왔어요. 소개시켜줄까요?\"</p>\n"
    "      </div>\n"
    "      <div class=\"reveal glass-card rounded-xl p-4\">\n"
    "        <p class=\"text-zinc-300 text-sm leading-relaxed\">\"소개팅 어플에서 먼저 연락 오는 사람이 생겼어요.\"</p>\n"
    "      </div>\n"
    "      <div class=\"reveal glass-card rounded-xl p-4\">\n"
    "        <p class=\"text-zinc-300 text-sm leading-relaxed\">\"인스타 올리자마자 DM 5개 왔는데 진짜인지 의심했어요.\"</p>\n"
    "      </div>\n"
    "      <div class=\"reveal glass-card rounded-xl p-4\">\n"
    "        <p class=\"text-zinc-300 text-sm leading-relaxed\">\"직장 동료가 '요즘 뭐 했어? 달라보인다'고 하더라고요.\"</p>\n"
    "      </div>\n"
    "      <div class=\"reveal glass-card rounded-xl p-4\">\n"
    "        <p class=\"text-zinc-300 text-sm leading-relaxed\">\"전 회사 여자 동료가 갑자기 밥 먹자고 연락이 왔어요.\"</p>\n"
    "      </div>\n"
    "      <div class=\"reveal glass-card rounded-xl p-4\">\n"
    "        <p class=\"text-zinc-300 text-sm leading-relaxed\">\"여자친구가 생겼습니다. 찍고 나서 2주 만에요.\"</p>\n"
    "      </div>\n"
    "    </div>\n"
    "  </div>\n"
    "</section>"
)
new_target_end = "    </div>\n  </div>\n</section>"
assert old_target_end in content, "ERROR: target_end not found"
content = content.replace(old_target_end, new_target_end, 1)
print("Step 2 done")

# ─────────────────────────────────────────────
# 3. 전환 서사 독립 섹션 삽입 (타겟 ~ 고객스토리1 사이)
# ─────────────────────────────────────────────
transition_section = (
    "\n<!-- ========== 5. 전환 서사 ========== -->\n"
    "<section class=\"bg-brand-dark py-14 md:py-28\">\n"
    "  <div class=\"max-w-2xl mx-auto px-6\">\n"
    "    <div class=\"reveal\">\n"
    "      <div class=\"glass-card rounded-2xl p-8 border border-brand-primary/20\">\n"
    "        <p class=\"text-zinc-400 text-sm text-center mb-6 tracking-wider uppercase\">저희가 다른 이유</p>\n"
    "        <h3 class=\"text-xl md:text-2xl font-black text-center mb-6\">편법이 아닌<br/><span class=\"text-brand-primary\">진짜 매력</span>을 만듭니다.</h3>\n"
    "        <div class=\"space-y-4 text-[15px] text-zinc-200 leading-[1.85] text-center\">\n"
    "          <p><span class=\"text-zinc-500 font-bold\">화술 X&nbsp;&nbsp;멘트 X</span></p>\n"
    "          <p>보는 순간 마음이 움직이는<br/><strong class=\"text-white\">외적 매력과 이미지</strong>를 설계합니다.</p>\n"
    "          <p>말 한 마디 없이<br/><strong class=\"text-white\">먼저 연락이 오는 상태</strong>를 만듭니다.</p>\n"
    "        </div>\n"
    "      </div>\n"
    "    </div>\n"
    "  </div>\n"
    "</section>\n\n"
)
old_story1 = "<!-- ========== 5. 고객 스토리 1 ========== -->"
new_story1 = transition_section + "<!-- ========== 6. 고객 스토리 1 ========== -->"
assert old_story1 in content, "ERROR: story1 marker not found"
content = content.replace(old_story1, new_story1, 1)
print("Step 3 done")

# ─────────────────────────────────────────────
# 4. 6개 인용 → 후기 섹션 하단에 통합
# ─────────────────────────────────────────────
quotes_block = (
    "\n    <!-- 직접 들은 한 마디 -->\n"
    "    <div class=\"reveal text-center mt-12 mb-6\">\n"
    "      <p class=\"text-zinc-500 text-sm tracking-wider uppercase\">직접 들은 한 마디</p>\n"
    "    </div>\n"
    "    <div class=\"grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-3\">\n"
    "      <div class=\"reveal glass-card rounded-xl p-4\">\n"
    "        <p class=\"text-zinc-300 text-sm leading-relaxed\">\"사진 바꾸고 나서 옛날 여사친한테 카톡 왔어요. 소개시켜줄까요?\"</p>\n"
    "      </div>\n"
    "      <div class=\"reveal glass-card rounded-xl p-4\">\n"
    "        <p class=\"text-zinc-300 text-sm leading-relaxed\">\"소개팅 어플에서 먼저 연락 오는 사람이 생겼어요.\"</p>\n"
    "      </div>\n"
    "      <div class=\"reveal glass-card rounded-xl p-4\">\n"
    "        <p class=\"text-zinc-300 text-sm leading-relaxed\">\"인스타 올리자마자 DM 5개 왔는데 진짜인지 의심했어요.\"</p>\n"
    "      </div>\n"
    "      <div class=\"reveal glass-card rounded-xl p-4\">\n"
    "        <p class=\"text-zinc-300 text-sm leading-relaxed\">\"직장 동료가 '요즘 뭐 했어? 달라보인다'고 하더라고요.\"</p>\n"
    "      </div>\n"
    "      <div class=\"reveal glass-card rounded-xl p-4\">\n"
    "        <p class=\"text-zinc-300 text-sm leading-relaxed\">\"전 회사 여자 동료가 갑자기 밥 먹자고 연락이 왔어요.\"</p>\n"
    "      </div>\n"
    "      <div class=\"reveal glass-card rounded-xl p-4\">\n"
    "        <p class=\"text-zinc-300 text-sm leading-relaxed\">\"여자친구가 생겼습니다. 찍고 나서 2주 만에요.\"</p>\n"
    "      </div>\n"
    "    </div>\n"
)

old_reviews_close = "    </div>\n  </div>\n</section>\n\n<!-- ========== 12. 프로세스 타임라인 =========="
new_reviews_close = "    </div>\n" + quotes_block + "  </div>\n</section>\n\n<!-- ========== 12. 프로세스 타임라인 =========="
assert old_reviews_close in content, "ERROR: reviews close not found"
content = content.replace(old_reviews_close, new_reviews_close, 1)
print("Step 4 done")

# ─────────────────────────────────────────────
# 5. 섹션 번호 정리 (역순)
# ─────────────────────────────────────────────
renumber = [
    ("<!-- ========== 6. 고객 스토리 2 ==========", "<!-- ========== 7. 고객 스토리 2 =========="),
    ("<!-- ========== 7. 사회적 가치 차별점 ==========", "<!-- ========== 8. 사회적 가치 차별점 =========="),
    ("<!-- ========== 8. 숫자 지표 ==========", "<!-- ========== 9. 숫자 지표 =========="),
    ("<!-- ========== 9. 작가 소개 ==========", "<!-- ========== 10. 작가 소개 =========="),
    ("<!-- ========== 10. 6단계 솔루션 ==========", "<!-- ========== 11. 6단계 솔루션 =========="),
    ("<!-- ========== 11. 후기 섹션 ==========", "<!-- ========== 12. 후기 섹션 =========="),
    ("<!-- ========== 13. 가격 안내 ==========", "<!-- ========== 14. 가격 안내 =========="),
    ("<!-- ========== 14. FAQ ==========", "<!-- ========== 15. FAQ =========="),
    ("<!-- ========== 15. Final CTA ==========", "<!-- ========== 16. Final CTA =========="),
    ("<!-- ========== 16. Footer ==========", "<!-- ========== 17. Footer =========="),
    ("<!-- ========== 17. Floating CTA ==========", "<!-- ========== 18. Floating CTA =========="),
]
for old, new in reversed(renumber):
    content = content.replace(old, new, 1)
print("Step 5 done")

with open(r'C:\Users\SuperNatural1\Code\CODE\styling\output\mens-moment.html', 'w', encoding='utf-8') as f:
    f.write(content)
print("\nAll done!")
