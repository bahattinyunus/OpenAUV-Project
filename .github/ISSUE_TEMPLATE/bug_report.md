name: Bug Report
description: Create a report to help us improve OpenAUV.
labels: ["bug"]
body:
  - type: markdown
    attributes:
      value: |
        Thanks for taking the time to fill out this bug report!
  - type: textarea
    id: what-happened
    attributes:
      label: What happened?
      description: Also tell us, what did you expect to happen?
      placeholder: Describe the bug here...
    validations:
      required: true
  - type: textarea
    id: environment
    attributes:
      label: Technical Environment
      description: OS version, ROS 2 version, etc.
      placeholder: e.g. Ubuntu 22.04, ROS 2 Humble
    validations:
      required: false
