#include "rclcpp/rclcpp.hpp"
#include "example_interfaces/msg/string.hpp"

class RobotNewsSubscriber : public rclcpp::Node
{
    public:
    RobotNewsSubscriber() : Node("robot_news_subscriber"), counter_(0)
    {
        subscriber_ = this->create_subscription<example_interfaces::msg::String>("robot_news", 10, std::bind(&RobotNewsSubscriber::subscriberNews, this, std::placeholders::_1));
        RCLCPP_INFO(this->get_logger(), "Robot News Subscriber has started.");
    }

    private:
    void subscriberNews(const example_interfaces::msg::String::SharedPtr msg)
    {
        RCLCPP_INFO(this->get_logger(), "Receiving : %s", msg->data.c_str());
    }
    rclcpp::Subscription<example_interfaces::msg::String>::SharedPtr subscriber_;
    rclcpp::TimerBase::SharedPtr timer_;
    int counter_;
};

int main(int argc, char **argv)
{
    rclcpp::init(argc, argv);
    auto node = std::make_shared<RobotNewsSubscriber>();
    rclcpp::spin(node);
    rclcpp::shutdown();
    return 0;
}