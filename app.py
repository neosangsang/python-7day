"""
Flask 기반 홈페이지 — 클래스와 함수로 구성
"""
from datetime import datetime

from flask import Flask, render_template


def get_current_year() -> int:
    """현재 연도를 반환하는 헬퍼 함수"""
    return datetime.now().year


def build_feature_list() -> list[dict[str, str]]:
    """홈 화면에 표시할 기능 목록을 만드는 함수"""
    return [
        {
            "title": "클래스",
            "body": "웹 앱 설정과 라우트 등록을 클래스로 묶어 관리합니다.",
        },
        {
            "title": "함수",
            "body": "페이지별 뷰와 데이터 준비 로직을 함수로 분리합니다.",
        },
        {
            "title": "Flask",
            "body": "가볍고 배우기 쉬운 파이썬 웹 프레임워크입니다.",
        },
    ]


class HomePageApp:
    """홈페이지 Flask 애플리케이션을 담당하는 클래스"""

    def __init__(self, name: str = __name__) -> None:
        self.app = Flask(name)
        self._register_routes()

    def _register_routes(self) -> None:
        """URL 경로와 뷰 함수를 연결"""
        self.app.add_url_rule("/", view_func=self.home, endpoint="home")
        self.app.add_url_rule("/about", view_func=self.about, endpoint="about")

    def home(self):
        """메인 홈 페이지"""
        return render_template(
            "index.html",
            greeting="안녕하세요!",
            description="파이썬 클래스와 함수로 만든 간단한 홈페이지입니다.",
            features=build_feature_list(),
            year=get_current_year(),
        )

    def about(self):
        """소개 페이지"""
        return render_template(
            "about.html",
            about_text=(
                "이 사이트는 Python 7day 학습용 프로젝트입니다. "
                "Flask, 클래스, 함수, HTML 템플릿을 함께 사용합니다."
            ),
            year=get_current_year(),
        )

    def run(self, debug: bool = True, port: int = 5000) -> None:
        """개발 서버 실행"""
        self.app.run(debug=debug, port=port)


def create_app() -> Flask:
    """앱 팩토리 — 배포나 테스트에서 재사용 가능"""
    return HomePageApp().app


if __name__ == "__main__":
    HomePageApp().run()
